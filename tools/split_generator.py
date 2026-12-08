"""Split the SBC course into gated micro-pages (staff-only testable build).

Reads the course HTML (m0..m9), splits each lesson at its video slots and
subsections, and emits a self-contained gated build:

  gated/dist/<id>.html        one micro-page per topic (brand CSS, player, gate)
  gated/dist/index.html       module map / progress rail entry
  gated/dist/manifest.json    ordered topic manifest (module, lesson, page, video)
  gated/dist/vid/ img/        assets copied from the course repo

Split rule (v1, deterministic):
  - a lesson's intro paragraphs open its first micro-page
  - every CLUB MEDIA SLOT (video) starts a new micro-page
  - every h3 starts a new micro-page
  - checks/tables/lists ride with the current page

The gate: Next stays disabled until the page's video reaches >=90% coverage
or fires `ended`; progress lives in localStorage until the progress spine
lands. Staff-only access is enforced at the web server (basic auth), and every
page ships <meta name="robots" content="noindex">.
"""
import argparse
import html as htmlmod
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_model import MODULE_FILES, parse_module, inline_runs, plain, decode  # noqa: E402

GATE_JS = """
(function () {
  var v = document.querySelector('video[data-gate]');
  var btn = document.getElementById('nextbtn');
  var bar = document.getElementById('gatebar');
  var label = document.getElementById('gatelabel');
  if (!v || !btn) { return; }
  var KEY = 'sbc.cover.' + document.body.dataset.page;
  var state = JSON.parse(localStorage.getItem(KEY) || '{"iv":[]}');
  var lastPos = null;
  function merge(a, b) {
    // merge interval [b[0], b[1]] into sorted disjoint array a
    var iv = a.concat([b]).sort(function (x, y) { return x[0] - y[0]; });
    var out = [];
    for (var i = 0; i < iv.length; i++) {
      var last = out[out.length - 1];
      if (last && iv[i][0] <= last[1] + 0.25) { last[1] = Math.max(last[1], iv[i][1]); }
      else { out.push([iv[i][0], iv[i][1]]); }
    }
    return out;
  }
  function watched() {
    var s = 0;
    for (var i = 0; i < state.iv.length; i++) { s += state.iv[i][1] - state.iv[i][0]; }
    return Math.min(s, v.duration || 1e9);
  }
  function pct() {
    if (!v.duration) return 0;
    return Math.min(100, Math.round(100 * watched() / v.duration));
  }
  function render() {
    var p = pct();
    if (bar) bar.style.width = p + '%';
    var unlocked = p >= 90;
    if (label) label.textContent = p >= 95 ? 'Watched' : p + '% watched' + (unlocked ? '' : ' — watch the rest to continue');
    btn.disabled = !unlocked;
    btn.classList.toggle('unlocked', unlocked);
  }
  v.addEventListener('timeupdate', function () {
    var t = v.currentTime;
    if (lastPos !== null && t > lastPos && t - lastPos <= 2.0) {
      // contiguous forward playback (2s gap threshold filters seek jumps)
      state.iv = merge(state.iv, [lastPos, t]);
    }
    lastPos = t;
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
    render();
  });
  v.addEventListener('seeked', function () { lastPos = v.currentTime; });
  render();
})();
"""


def runs_to_html(runs):
    out = []
    for t, b, i, c in runs:
        t = htmlmod.escape(t)
        if b:
            t = f"<strong>{t}</strong>"
        if i:
            t = f"<em>{t}</em>"
        out.append(t)
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, help="course repo root")
    ap.add_argument("--out", required=True, help="gated build output dir")
    args = ap.parse_args()

    dist = args.out
    if os.path.exists(dist):
        shutil.rmtree(dist)
    os.makedirs(dist)

    # brand CSS + fonts travel from the rebranded course pages
    src_css = ""
    fonts_links = ""
    m5 = open(os.path.join(args.site, "m5.html"), encoding="utf-8").read()
    css = re.search(r"<style>(.*?)</style>", m5, re.S)
    if css:
        src_css = css.group(1)
    fl = re.findall(r'<link[^>]*fonts\.g[^>]*>', m5)
    fonts_links = "\n".join(fl)

    manifest = {"modules": []}
    page_no = 0

    def page_id(mod, les, seq):
        return f"p-{mod}-{les.replace('.', '-')}-{seq}"

    for fname in MODULE_FILES:
        path = os.path.join(args.site, fname)
        if not os.path.exists(path):
            continue
        mod = parse_module(path)
        mmod = {
            "module": mod["module_number"], "title": mod["module_title"],
            "file": fname, "lessons": [],
        }
        body_mod = []

        for les in mod["lessons"]:
            lno = les["lesson_number"]
            pages = []          # each: {"title":..., "blocks":[(kind, raw)]}
            cur = {"title": f"Lesson {lno} — {les['title']}", "blocks": []}
            first_para_done = False

            def flush():
                nonlocal cur
                if cur["blocks"]:
                    pages.append(cur)
                cur = {"title": None, "blocks": []}

            for kind, raw in les["tokens"]:
                if kind == "p":
                    if "of 9" in raw and "SBC Skipper ·" in raw:
                        continue
                    t = plain(raw)
                    if not t:
                        continue
                    if not first_para_done:
                        cur["blocks"].append(("p", raw))
                        first_para_done = True
                    else:
                        cur["blocks"].append(("p", raw))
                elif kind == "slot":
                    flush()
                    sb_m = re.search(r'<span class="slot-body">([^<]*)</span>', raw)
                    if sb_m:
                        cur["title"] = decode(sb_m.group(1)).replace("VIDEO - ", "").replace("STILLS - ", "").strip() or None
                    cur["blocks"].append(("slot", raw))
                    first_para_done = True
                elif kind == "h3":
                    flush()
                    cur["title"] = plain(raw) or None
                    cur["blocks"].append(("h3", raw))
                elif kind in ("chevlist", "ul", "ol", "table", "check", "diagram",
                              "figure", "tilegrid", "svgdiagram"):
                    cur["blocks"].append((kind, raw))
                # unknown kinds ignored
            flush()
            if not pages:
                continue

            lpages = []
            for si, pg in enumerate(pages, 1):
                pid = page_id(mod["module_number"], lno, si)
                title = pg["title"] or (f"Lesson {lno} — {les['title']} (part {si})")
                slot_m = next((b for k, b in pg["blocks"] if k == "slot"), None)
                vid = None
                if slot_m:
                    mm = re.search(r'([MS]\dN?-\d\d)', slot_m)
                    if mm:
                        vid = mm.group(1)
                lpages.append({"id": pid, "title": title, "video": vid,
                               "blocks": pg["blocks"]})
                page_no += 1

                # ---- render the micro-page ----
                content = []
                vid_tag = None
                for k, b in pg["blocks"]:
                    if k == "p":
                        content.append(f"<p>{runs_to_html(inline_runs(b))}</p>")
                    elif k == "slot":
                        sb = re.search(r'<span class="slot-body">([^<]*)</span>', b)
                        slot_text = decode(sb.group(1)) if sb else ""
                        mm = re.search(r'([MS]\dN?-\d\d)', slot_text)
                        fname_v = f"vid/{mm.group(1)}.mp4" if mm else None
                        if fname_v and os.path.exists(os.path.join(args.site, fname_v)):
                            vid_tag = (f'<video data-gate controls preload="metadata" '
                                       f'style="width:100%;border-radius:4px" src="{fname_v}"></video>')
                            content.append(vid_tag)
                        else:
                            content.append(f'<div class="slot">CLUB MEDIA SLOT · {slot_text}</div>')
                    elif k == "h3":
                        content.append(f"<h3>{runs_to_html(inline_runs(b))}</h3>")
                    elif k == "check":
                        label_m = re.search(r'<span class="check-tag">([^<]*)</span>', b)
                        label = decode(label_m.group(1)).replace("»", "").strip() if label_m else "CHECK"
                        rest = plain(b.split("</span>", 1)[1] if "</span>" in b else b)
                        content.append(f'<div class="check"><span class="check-tag">{label} » </span>{rest}</div>')
                    elif k == "chevlist":
                        items = "".join(f"<li>{runs_to_html(inline_runs(li))}</li>"
                                        for li in re.findall(r"<li[^>]*>(.*?)</li>", b, re.S))
                        content.append(f'<ul class="chevlist">{items}</ul>')
                    elif k in ("ul", "ol"):
                        items = "".join(f"<li>{runs_to_html(inline_runs(li))}</li>"
                                        for li in re.findall(r"<li[^>]*>(.*?)</li>", b, re.S))
                        tag = "ol" if k == "ol" else "ul"
                        content.append(f"<{tag}>{items}</{tag}>")
                    elif k == "table":
                        content.append(b)
                    elif k in ("diagram", "figure", "tilegrid", "svgdiagram"):
                        content.append(b)

                gate = ""
                if vid_tag:
                    gate = (f'<div class="gate"><div class="gatebar"><div id="gatebar"></div></div>'
                            f'<div id="gatelabel" class="gatelabel"></div></div>')

                nextbtn = ""
                unlocked_now = vid_tag is None
                dis = "" if unlocked_now else " disabled"
                cls = "nextbtn unlocked" if unlocked_now else "nextbtn"
                nextbtn = (f'<button id="nextbtn" class="{cls}"{dis} '
                           'onclick="window.__next && window.__next()">Continue »»</button>')

                doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{title} · SBC Skipper</title>
{fonts_links}
<link rel="stylesheet" href="gated.css">
<style>.gate{{margin:14px 0 6px}}.gatebar{{height:6px;background:rgba(0,49,83,.10);border-radius:3px;overflow:hidden}}
#gatebar{{height:100%;width:0;background:var(--gold);transition:width .3s}}
.gatelabel{{font-family:'Space Mono',ui-monospace,monospace;font-size:10px;letter-spacing:.08em;color:var(--muted);margin-top:5px}}
.nextbtn{{font-family:'DM Sans',sans-serif;background:var(--gold);color:var(--navy);border:none;padding:11px 22px;
border-radius:2px 12px 2px 12px;font-size:14px;font-weight:700;opacity:.45;cursor:not-allowed}}
.nextbtn.unlocked{{opacity:1;cursor:pointer}}
.lesson{{max-width:720px}}
</style>
</head><body data-page="{pid}">
<header><div class="wrap"><div class="eyebrow">MODULE {mod['module_number']} · SBC · SUBSCRIPTION BOAT CLUB · AUCKLAND</div>
<h1>Lesson {lno} — <em>{les['title']}</em></h1></div></header>
<nav class="toc2"><a href="index.html">← Module map</a></nav>
<main><div class="wrap"><section class="lesson">
{"".join(content)}
{gate}
{nextbtn}
</section></div></main>
<script>window.__next = function(){{ location.href = '{pid if False else ""}NEXT'; }};</script>
<script>{GATE_JS}</script>
</body></html>"""
                with open(os.path.join(dist, pid + ".html"), "w", encoding="utf-8") as fh:
                    fh.write(doc)
            mmod["lessons"].append({"lesson": lno, "title": les["title"], "pages": lpages})

        manifest["modules"].append(mmod)

    # ---- rewrite NEXT links from the manifest (order-aware) ----
    order = []
    for mmod in manifest["modules"]:
        for les in mmod["lessons"]:
            for pg in les["pages"]:
                order.append(pg["id"])
    for i, pid in enumerate(order):
        nxt = order[i + 1] if i + 1 < len(order) else None
        pfile = os.path.join(dist, pid + ".html")
        t = open(pfile, encoding="utf-8").read()
        target = (nxt + ".html") if nxt else "index.html"
        t = t.replace("'NEXT';", f"'{target}';").replace("location.href = 'NEXT';", f"location.href = '{target}';")
        open(pfile, "w", encoding="utf-8").write(t)

    # ---- module map index ----
    index = ['<!doctype html><html lang="en"><head><meta charset="utf-8">'
             '<meta name="robots" content="noindex,nofollow">'
             '<title>SBC Skipper · gated build</title>', fonts_links,
             '<style>main a{color:var(--navy);text-decoration:none;border-bottom:1px solid var(--gold)}'
             'main a:hover{color:var(--orange)}main{max-width:720px}h2{margin-bottom:2px}h3{margin:14px 0 4px}</style>',
             f'<link rel="stylesheet" href="gated.css"></head><body>',
             '<header><div class="wrap"><div class="eyebrow">STAFF GATED BUILD · DO NOT SHARE</div>'
             '<h1>SBC Skipper — <em>the course map</em></h1></div></header><main><div class="wrap">']
    for mmod in manifest["modules"]:
        index.append(f'<h2>Module {mmod["module"]} — {mmod["title"]}</h2>')
        for les in mmod["lessons"]:
            index.append(f'<h3>Lesson {les["lesson"]} — {les["title"]}</h3><ul>')
            for pg in les["pages"]:
                index.append(f'<li><a href="{pg["id"]}.html">{pg["title"]}</a>'
                             f'{" · 🎬" if pg["video"] else ""}</li>')
            index.append("</ul>")
    index.append("</div></main></body></html>")
    with open(os.path.join(dist, "index.html"), "w", encoding="utf-8") as fh:
        fh.write("".join(index))

    with open(os.path.join(dist, "gated.css"), "w", encoding="utf-8") as fh:
        fh.write(src_css)
    manifest["pages_total"] = page_no
    with open(os.path.join(dist, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=1, ensure_ascii=False)

    # ---- assets ----
    shutil.copytree(os.path.join(args.site, "vid"), os.path.join(dist, "vid"),
                    ignore=shutil.ignore_patterns())
    shutil.copytree(os.path.join(args.site, "img"), os.path.join(dist, "img"),
                    ignore=shutil.ignore_patterns())
    print(f"gated build: {page_no} micro-pages | modules: {len(manifest['modules'])} | dist: {dist}")


if __name__ == "__main__":
    main()
