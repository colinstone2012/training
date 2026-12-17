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

# modules whose end-of-course "Section N Quiz" page is generated (gates the
# next module behind an 80% pass). Add a module here once its bank is rebuilt
# from the current taught text - stale banks must not gate progression.
QUIZ_MODULES = {"m1.html"}

GATE_JS = """
(function () {
  var vs = Array.prototype.slice.call(document.querySelectorAll('video[data-gate]'));
  var btn = document.getElementById('nextbtn');
  var bar = document.getElementById('gatebar');
  var label = document.getElementById('gatelabel');
  if (!vs.length || !btn) { return; }
  var KEY = 'sbc.cover.' + document.body.dataset.page;
  var saved = null;
  try { saved = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  var ivs;
  if (saved && saved.ivs && saved.ivs.length === vs.length) { ivs = saved.ivs; }
  else if (saved && saved.iv && vs.length === 1) { ivs = [saved.iv]; }
  else { ivs = vs.map(function () { return []; }); }
  while (ivs.length < vs.length) { ivs.push([]); }
  var lastPos = vs.map(function () { return null; });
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
  function watched(i) {
    var s = 0;
    var iv = ivs[i], v = vs[i];
    for (var k = 0; k < iv.length; k++) { s += iv[k][1] - iv[k][0]; }
    return Math.min(s, v.duration || 1e9);
  }
  function pct() {
    // every grouped video must be genuinely watched; the page opens at the worst one
    var worst = 100;
    for (var i = 0; i < vs.length; i++) {
      if (!vs[i].duration) { return 0; }
      worst = Math.min(worst, Math.min(100, Math.round(100 * watched(i) / vs[i].duration)));
    }
    return worst;
  }
  function render() {
    var p = pct();
    if (bar) bar.style.width = p + '%';
    var unlocked = p >= 90;
    if (label) label.textContent = p >= 95 ? 'Watched' : p + '% watched' + (unlocked ? '' : ' — watch the rest to continue');
    btn.disabled = !unlocked;
    btn.classList.toggle('unlocked', unlocked);
  }
  vs.forEach(function (v, i) {
    v.addEventListener('timeupdate', function () {
      var t = v.currentTime;
      if (lastPos[i] !== null && t > lastPos[i] && t - lastPos[i] <= 2.0) {
        // contiguous forward playback (2s gap threshold filters seek jumps)
        ivs[i] = merge(ivs[i], [lastPos[i], t]);
      }
      lastPos[i] = t;
      try { localStorage.setItem(KEY, JSON.stringify({ ivs: ivs })); } catch (e) {}
      render();
    });
    v.addEventListener('seeked', function () { lastPos[i] = v.currentTime; });
  });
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


MAP_CSS = """
:root{--blue:#003153;--gold:#EAB965;--white:#FFFFFF;--ink2:rgba(0,49,83,.68);--rule:rgba(0,49,83,.14);--track:rgba(0,49,83,.28)}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'DM Sans',-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--blue);background:var(--white);line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:780px;margin:0 auto;padding:0 24px}
a{color:inherit}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:2px}

.mh{background:var(--blue);color:var(--white);padding:40px 0 48px}
.mh .logo{display:block;height:34px;width:auto;margin-bottom:44px}
.mh h1{font-family:'Hanken Grotesk','DM Sans',sans-serif;font-weight:800;font-size:clamp(40px,7vw,64px);line-height:1;letter-spacing:-.02em}
.mh .lede{margin-top:16px;max-width:34em;font-size:17px;color:rgba(255,255,255,.82)}
.mh .go{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-top:30px}
.resume{display:inline-flex;flex-direction:column;background:var(--gold);color:var(--blue);text-decoration:none;
  padding:13px 24px 14px;border-radius:2px 14px 2px 14px;font-weight:700;font-size:16px;line-height:1.25}
.resume small{font-weight:500;font-size:13px;opacity:.8}
.resume:hover{background:var(--white)}
.overall{font-size:15px;color:rgba(255,255,255,.82)}
.overall .bar{display:block;width:180px;height:4px;margin-top:8px;background:rgba(255,255,255,.18);border-radius:2px;overflow:hidden}
.overall .bar i{display:block;height:100%;width:0;background:var(--gold)}

.route{list-style:none;padding:40px 0 24px}
.leg{position:relative;padding-left:76px;--p:0}
.leg::before{content:"";position:absolute;left:26px;top:0;bottom:0;width:4px;
  background:linear-gradient(var(--gold) calc(var(--p)*100%),transparent 0),
  repeating-linear-gradient(to bottom,var(--track) 0 7px,transparent 7px 14px)}
.leg:first-child::before{top:28px}
.leg:last-child::before{bottom:auto;height:28px}
.leg summary{list-style:none;cursor:pointer;display:block;padding:14px 0 18px}
.leg summary::-webkit-details-marker{display:none}
.wp{position:absolute;left:4px;top:8px;width:48px;height:48px;border-radius:50%;background:var(--white);
  border:3px solid var(--blue);display:grid;place-items:center;
  font-family:'Hanken Grotesk',sans-serif;font-weight:800;font-size:20px}
.leg.started .wp{border-color:var(--gold)}
.leg.done .wp{background:var(--gold);border-color:var(--gold)}
.mt{display:block;font-family:'Hanken Grotesk',sans-serif;font-weight:700;font-size:22px;line-height:1.2;letter-spacing:-.01em;padding-right:36px;position:relative}
.mt::after{content:"";position:absolute;right:6px;top:.35em;width:9px;height:9px;border-right:2.5px solid var(--blue);border-bottom:2.5px solid var(--blue);transform:rotate(45deg);transition:transform .2s}
details[open] .mt::after{transform:rotate(-135deg);top:.55em}
.ms{display:block;margin-top:3px;font-size:14px;color:var(--ink2)}
.leg summary:hover .mt{text-decoration:underline;text-decoration-color:var(--gold);text-decoration-thickness:3px;text-underline-offset:5px}

.lessons{list-style:none;margin:-4px 0 22px;border-top:1px solid var(--rule)}
.lessons li{border-bottom:1px solid var(--rule)}
.lessons a{display:grid;grid-template-columns:3.2em 1fr auto;align-items:baseline;gap:12px;padding:11px 4px;text-decoration:none}
.lessons a:hover{background:rgba(234,185,101,.16)}
.ln{font-family:'Hanken Grotesk',sans-serif;font-weight:700;font-size:14px;color:var(--ink2)}
.ltt{font-size:16px}
.dots{display:flex;gap:4px;align-self:center}
.dots i{width:8px;height:8px;border-radius:50%;border:1.5px solid var(--track)}
.dots i.on{background:var(--gold);border-color:var(--gold)}

.foot{padding:8px 0 56px;font-size:14px;color:var(--ink2)}
@media (max-width:560px){
  .wrap{padding:0 18px}
  .leg{padding-left:60px}
  .leg::before{left:20px}
  .wp{width:40px;height:40px;font-size:17px;left:2px;top:10px}
  .mt{font-size:19px}
  .lessons a{grid-template-columns:2.8em 1fr;row-gap:4px}
  .dots{grid-column:2}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
.lessons a.locked{opacity:.4;cursor:not-allowed}
.lessons a.locked .ln::after{content:" \1F512";font-size:.8em}
"""

MAP_JS = """
(function(){
  var C = JSON.parse(document.getElementById('course').textContent);
  function done(id){ try { return localStorage.getItem('sbc.done.' + id) === '1'; } catch (e) { return false; } }
  var total = 0, finished = 0, next = null;
  C.forEach(function(m){
    var mt = 0, md = 0;
    m.l.forEach(function(l){
      l.p.forEach(function(id, i){
        total++; mt++;
        var d = done(id);
        if (d) { finished++; md++; }
        else if (!next) next = { id: id, m: m, l: l };
        var dot = document.querySelector('[data-dot="' + id + '"]');
        if (dot && d) dot.classList.add('on');
      });
    });
    var leg = document.querySelector('[data-mod="' + m.n + '"]');
    leg.style.setProperty('--p', mt ? md / mt : 0);
    if (md === mt) leg.classList.add('done');
    else if (md > 0) leg.classList.add('started');
    if (md) leg.querySelector('.ms').textContent = m.les + ', ' + (md === mt ? 'all done' : md + ' of ' + mt + ' pages done');
  });
  var r = document.getElementById('resume');
  if (finished === total) {
    r.innerHTML = 'Course complete<small>Pick any module to review it</small>';
    r.href = '#route';
  } else if (finished > 0 && next) {
    r.innerHTML = 'Continue<small>Lesson ' + next.l.n + ': ' + next.l.t + '</small>';
    r.href = next.id + '.html';
    var leg = document.querySelector('[data-mod="' + next.m.n + '"] details');
    if (leg) leg.open = true;
  }
  document.getElementById('overall-n').textContent = finished + ' of ' + total + ' pages done';
  document.getElementById('overall-bar').style.width = (100 * finished / total) + '%';
  // sequential unlock: a page opens only after every earlier page is done
  // (review of completed pages stays possible; the frontier page is next)
  var flat = [];
  C.forEach(function(m){ m.l.forEach(function(l){ l.p.forEach(function(id){ flat.push(id); }); }); });
  function unlocked(idx){ for (var k = 0; k < idx; k++) { if (!done(flat[k])) return false; } return true; }
  document.querySelectorAll('a[data-first]').forEach(function(a){
    var idx = flat.indexOf(a.getAttribute('data-first'));
    if (idx < 0 || !unlocked(idx)) { a.classList.add('locked'); a.removeAttribute('href'); }
  });
})();
"""


def slot_ids(slot_text):
    """All media slot IDs in a slot-body string, matching media.js idsOf():
    slash notation (M1-03/04) expands to per-ID list; letter suffixes stay
    their own IDs (M5-02a M5-02b ...)."""
    ids = []
    for raw in re.findall(r'\b[MS]\dN?-\d\d[a-z]?(?:/\d\d)?\b', slot_text or ''):
        parts = raw.split('/')
        prefix = parts[0].split('-')[0] + '-'
        ids.append(parts[0])
        ids.extend(prefix + p for p in parts[1:])
    return list(dict.fromkeys(ids))


def build_map(manifest, fonts_links, page_total):
    """Module map: the course drawn as a plotted track, one waypoint per module."""
    esc = htmlmod.escape
    data = []
    legs = []
    for m in manifest["modules"]:
        lessons = m["lessons"]
        npages = sum(len(l["pages"]) for l in lessons)
        summary = (f'{len(lessons)} lesson{"s" if len(lessons) != 1 else ""}, '
                   f'{npages} page{"s" if npages != 1 else ""}')
        data.append({"n": m["module"], "les": f'{len(lessons)} lesson{"s" if len(lessons) != 1 else ""}',
                     "l": [{"n": l["lesson"], "t": l["title"], "p": [p["id"] for p in l["pages"]]}
                           for l in lessons]})
        rows = []
        for l in lessons:
            dots = "".join(f'<i data-dot="{p["id"]}"></i>' for p in l["pages"])
            rows.append(f'<li><a href="{l["pages"][0]["id"]}.html" data-first="{l["pages"][0]["id"]}"><span class="ln">{esc(l["lesson"])}</span>'
                        f'<span class="ltt">{esc(l["title"])}</span><span class="dots" aria-hidden="true">{dots}</span></a></li>')
        legs.append(
            f'<li class="leg" data-mod="{esc(m["module"])}"><details>'
            f'<summary><span class="wp" aria-hidden="true">{esc(m["module"])}</span>'
            f'<span class="mt">{esc(m["title"])}</span><span class="ms">{summary}</span></summary>'
            f'<ol class="lessons">{"".join(rows)}</ol></details></li>')
    first = manifest["modules"][0]["lessons"][0]["pages"][0]["id"]
    nmods = len(manifest["modules"])
    course_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Skipper course · SBC</title>
<link rel="icon" href="img/brand/favicon-32.png">
{fonts_links}
<style>{MAP_CSS}</style>
</head><body>
<header class="mh"><div class="wrap">
<img class="logo" src="img/brand/SBC-Rev-descriptor-horiz.svg" alt="SBC">
<h1>Skipper course</h1>
<p class="lede">{nmods} modules, from your first look at the SF545 to handing the boat back.
Each video has to be watched before the next page opens.</p>
<div class="go">
<a class="resume" id="resume" href="{first}.html">Start the course<small>Module 0: {esc(manifest["modules"][0]["title"])}</small></a>
<p class="overall"><span id="overall-n">0 of {page_total} pages done</span><span class="bar"><i id="overall-bar"></i></span></p>
</div>
</div></header>
<main class="wrap">
<ol class="route" id="route">
{"".join(legs)}
</ol>
<p class="foot">For SBC staff only. Your progress is saved in this browser.</p>
</main>
<script type="application/json" id="course">{course_json}</script>
<script>{MAP_JS}</script>
</body></html>"""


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
        # per-section quiz support: module pages carry a self-contained quiz
        # script (bank + engine); lessons may carry inline mini-quiz sections
        mtxt = open(path, encoding="utf-8").read()
        sm = re.search(r"<script>(const BANK=.*?)</script>", mtxt, re.S)
        quiz_script = sm.group(1) if sm else ""
        quiz_css = ""
        cssm = re.search(r"<style>(.*?)</style>", mtxt, re.S)
        if cssm:
            qrules = [r.strip() for r in re.findall(r"[^{}]+\{[^}]*\}", cssm.group(1))
                      if re.search(r"\.quiz|\.qcard|\.opt|\.why|\.dots|\.dot|\.score|\.startbtn|\.nextq|\.qmeta|\.qstem",
                                   r.split("{")[0])]
            quiz_css = "\n".join(qrules)
        has_quiz = fname in QUIZ_MODULES
        qb_name = ""
        if has_quiz and quiz_script:
            qb_name = "qb-" + os.path.splitext(fname)[0] + ".js"
            with open(os.path.join(dist, qb_name), "w", encoding="utf-8") as qf:
                qf.write(quiz_script)
        mmod = {
            "module": mod["module_number"], "title": mod["module_title"],
            "file": fname, "lessons": [],
        }
        body_mod = []

        for les in mod["lessons"]:
            lno = les["lesson_number"]
            onepage = les.get("onepage", False)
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
                    if re.search(r"of \d+", raw) and "SBC Skipper ·" in raw:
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
                    # consecutive video slots share one page (e.g. 1.1's two
                    # walkthrough videos, 1.2's engine videos, 4.10's berth pair);
                    # a data-onepage lesson keeps every slot and h3 on one page
                    if onepage or (cur["blocks"] and all(k == "slot" for k, _ in cur["blocks"])):
                        pass
                    else:
                        flush()
                    sb_m = re.search(r'<span class="slot-body">([^<]*)</span>', raw)
                    if sb_m and not cur["title"]:
                        cur["title"] = decode(sb_m.group(1)).replace("VIDEO - ", "").replace("STILLS - ", "").strip() or None
                    cur["blocks"].append(("slot", raw))
                    first_para_done = True
                elif kind == "h3":
                    if not onepage:
                        flush()
                    if not cur["title"]:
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
                            imgs = []
                            for sid in slot_ids(slot_text):
                                for ext in ("jpg", "png"):
                                    f_img = f"img/{sid}.{ext}"
                                    if os.path.exists(os.path.join(args.site, f_img)):
                                        imgs.append(f_img)
                                        break
                            if imgs:
                                desc = re.sub(r'\b[MS]\dN?-\d\d[a-z]?(?:/\d\d)?\b', '', slot_text)
                                desc = desc.replace("STILLS - ", "").replace("VIDEO - ", "").strip(" \u00b7-\u2014")
                                for f_img in imgs:
                                    content.append(f'<img src="{f_img}" alt="{desc}" '
                                                   f'style="width:100%;border-radius:4px;margin:6px 0">')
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
<script>window.__next = function(){{ try {{ localStorage.setItem('sbc.done.{pid}', '1'); }} catch (e) {{}} location.href = 'NEXT'; }};</script>
<script>{GATE_JS}</script>
</body></html>"""
                with open(os.path.join(dist, pid + ".html"), "w", encoding="utf-8") as fh:
                    fh.write(doc)
            mmod["lessons"].append({"lesson": lno, "title": les["title"], "pages": lpages})

        # ---- end-of-course "Section N Quiz" page (gates the next module) ----
        if has_quiz and quiz_script and qb_name:
            n = mod["module_number"]
            qpid = f"p-{n}-quiz"
            qtitle = f"Section {n} Quiz"
            quiz_sec_m = re.search(r'<section class="quiz" id="quiz">.*?</section>', mtxt, re.S)
            quiz_sec = quiz_sec_m.group(0) if quiz_sec_m else ""
            qdoc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{qtitle} · SBC Skipper</title>
{fonts_links}
<link rel="stylesheet" href="gated.css">
<style>.lesson{{max-width:720px}}
.nextbtn{{font-family:'DM Sans',sans-serif;background:var(--gold);color:var(--navy);border:none;padding:11px 22px;
border-radius:2px 12px 2px 12px;font-size:14px;font-weight:700;opacity:.45;cursor:not-allowed}}
.nextbtn.unlocked{{opacity:1;cursor:pointer}}
.qhint{{font-family:'DM Sans',sans-serif;font-size:13px;color:var(--muted);margin:10px 0}}
</style>
<style>{quiz_css}</style>
</head><body data-page="{qpid}">
<header><div class="wrap"><div class="eyebrow">MODULE {n} · SBC · SUBSCRIPTION BOAT CLUB · AUCKLAND</div>
<h1>Lesson {n}.8 — <em>{qtitle}</em></h1></div></header>
<nav class="toc2"><a href="index.html">← Module map</a></nav>
<main><div class="wrap"><section class="lesson">
{quiz_sec}
<p class="qhint" id="qhint">Pass the quiz (80%) to continue to the next module.</p>
<button id="nextbtn" class="nextbtn" disabled onclick="window.__next && window.__next()">Continue »»</button>
</section></div></main>
<script>window.__next = function(){{ try {{ localStorage.setItem('sbc.done.{qpid}', '1'); }} catch (e) {{}} location.href = 'NEXT'; }};</script>
<script src="{qb_name}"></script>
</body></html>"""
            with open(os.path.join(dist, qpid + ".html"), "w", encoding="utf-8") as fh:
                fh.write(qdoc)
            mmod["lessons"].append({"lesson": f"{n}.8", "title": qtitle,
                                    "pages": [{"id": qpid, "title": qtitle, "video": None, "blocks": []}]})
            page_no += 1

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
    with open(os.path.join(dist, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(build_map(manifest, fonts_links, page_no))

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
