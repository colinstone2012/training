"""Ingest a marked-up SBC work document (docx) and map the team's changes
back onto the course site.

Usage:
  python3 tools/content_ingest.py --doc <marked-up.docx> --site /path/to/repo \
      [--labels drive_labels.json] [--out report-dir] [--apply]

Produces:
  changes-report.md   human-readable punch list, grouped by lesson
  changes.json        machine-readable change list

--apply additionally rewrites the site HTML for unambiguous paragraph
replacements (full-paragraph text edits). Insertions, deletions and partial-run
edits are reported for manual application. Table-cell edits are out of scope
for v1 and reported as manual work.
"""
import argparse
import difflib
import html as htmlmod
import json
import os
import re
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_model import MODULE_FILES, inline_runs, parse_module, load_drive_labels, decode, plain, chev_item  # noqa: E402

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def parse_docx(path):
    z = zipfile.ZipFile(path)
    doc = etree.fromstring(z.read("word/document.xml"))
    comments = {}
    if "word/comments.xml" in z.namelist():
        c = etree.fromstring(z.read("word/comments.xml"))
        for com in c.findall(W + "comment"):
            comments[com.get(W + "id")] = {
                "author": com.get(W + "author", ""),
                "text": " ".join("".join(com.itertext()).split())}
    return doc, comments


def para_runs(p):
    """[(text, bold, italic, state)] state in {keep, ins, del}."""
    runs = []
    state = ["keep"]

    def walk(el):
        if el.tag == W + "ins":
            state[0] = "ins"
            for c in el:
                walk(c)
            state[0] = "keep"
            return
        if el.tag == W + "del":
            state[0] = "del"
            for c in el:
                walk(c)
            state[0] = "keep"
            return
        if el.tag == W + "r":
            rpr = el.find(W + "rPr")
            bold = italic = False
            if rpr is not None:
                b = rpr.find(W + "b")
                i = rpr.find(W + "i")
                bold = b is not None and b.get(W + "val") not in ("0", "false")
                italic = i is not None and i.get(W + "val") not in ("0", "false")
            t = el.find(W + "t")
            if t is None:
                t = el.find(W + "delText")
            if t is not None and t.text:
                runs.append((t.text, bold, italic, state[0]))
            return
        for c in el:
            walk(c)

    walk(p)
    return runs


def para_text(p, mode="effective"):
    runs = para_runs(p)
    if mode == "effective":
        keep = lambda s: s != "del"
    elif mode == "base":
        keep = lambda s: s != "ins"
    elif mode == "removed":
        keep = lambda s: s == "del"
    else:
        keep = lambda s: True
    return norm("".join(t for t, b, i, s in runs if keep(s)))


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def style_of(p):
    ppr = p.find(W + "pPr")
    if ppr is None:
        return ""
    st = ppr.find(W + "pStyle")
    return st.get(W + "val") if st is not None else ""


def docx_items(doc, comments):
    """Top-level content paragraphs -> aligned items list (in document order)."""
    body = doc.find(W + "body")
    items = []
    lesson = None
    for p in body.findall(W + "p"):
        st = style_of(p)
        if st == "Heading1":
            lesson = None  # module boundary — no lesson applies until the next heading
            continue
        if st == "Heading2":
            m = re.match(r"Lesson ([\d.]+)", norm(para_text(p)))
            lesson = m.group(1) if m else lesson
            continue
        eff = norm(para_text(p, "effective"))
        base = norm(para_text(p, "base"))
        removed = norm(para_text(p, "removed"))
        if not eff and not removed:
            continue
        if re.fullmatch(r"[―—-]{6,}", eff):
            continue  # decorative lesson separators are doc-only
        # strip the Drive suffix the generator adds to slot lines
        cmp_text = re.sub(r" · Drive file: [^·]+$", "", eff)
        cmp_base = re.sub(r" · Drive file: [^·]+$", "", base)
        if st == "SBCDiagram":
            m = re.search(r"Drive: ([^—]*) —", cmp_text)
            cmp_text = "DIAGRAM " + (m.group(1).strip() if m and m.group(1).strip() else "(site drawing)")
            cmp_base = cmp_text
        comments_here = [comments[el.get(W + "id")] for el in p.iter()
                         if el.tag == W + "commentRangeStart" and el.get(W + "id") in comments]
        items.append({"lesson": lesson, "style": st, "text": eff, "cmp": cmp_text,
                      "base": cmp_base, "removed": removed, "comments": comments_here,
                      "runs": para_runs(p)})
    return items


def site_items(mod, les, video_labels):
    """Site elements for one lesson -> (kind, cmp_text, raw) — normalised exactly
    like the generator writes them."""
    out = []
    for kind, raw in les["tokens"]:
        if kind == "p":
            if "of 9" in raw and "SBC Skipper ·" in raw:
                continue
            t = plain(raw)
            if t:
                out.append(("p", t, raw))
        elif kind == "h3":
            out.append(("h3", plain(raw), raw))
        elif kind == "chevlist":
            for li in re.findall(r"<li[^>]*>(.*?)</li>", raw, re.S):
                t = chev_item(li)
                if t:
                    out.append(("li", t, li))
        elif kind == "ul":
            for li in re.findall(r"<li[^>]*>(.*?)</li>", raw, re.S):
                t = plain(li)
                if t:
                    out.append(("li", t, li))
        elif kind == "ol":
            for n, li in enumerate(re.findall(r"<li[^>]*>(.*?)</li>", raw, re.S), 1):
                t = plain(f"{n}. {li}")
                if t:
                    out.append(("oli", t, li))
        elif kind == "check":
            label_m = re.search(r'<span class="check-tag">([^<]*)</span>', raw)
            label = htmlmod.unescape(label_m.group(1)).replace("»", "").strip() if label_m else "CHECK"
            rest = plain(raw.split("</span>", 1)[1] if "</span>" in raw else raw)
            out.append(("check", f"{label} » {rest}", raw))
        elif kind == "slot":
            body_m = re.search(r'<span class="slot-body">([^<]*)</span>', raw)
            body = htmlmod.unescape(body_m.group(1)) if body_m else plain(raw)
            out.append(("slot", f"CLUB MEDIA SLOT · {body}", raw))
        elif kind == "svgdiagram":
            out.append(("diagram", "DIAGRAM (site drawing)", raw))
        elif kind in ("diagram", "figure", "tilegrid"):
            for src, attrs in re.findall(r'<img src="(img/[^"]+)"([^>]*)>', raw):
                out.append(("diagram", "DIAGRAM " + os.path.basename(src), src))
    return out


def load_site(site):
    modules = []
    for fname in MODULE_FILES:
        path = os.path.join(site, fname)
        if os.path.exists(path):
            modules.append(parse_module(path))
    return modules


def runs_to_html(runs):
    out = []
    for t, b, i in runs:
        t = htmlmod.escape(t)
        if b:
            t = f"<strong>{t}</strong>"
        if i:
            t = f"<em>{t}</em>"
        out.append(t)
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doc", required=True)
    ap.add_argument("--site", required=True)
    ap.add_argument("--labels", default=None, help="drive_labels.json (optional)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    video_labels, _ = load_drive_labels(args.labels) if args.labels and os.path.exists(args.labels) else ({}, {})
    doc, comments = parse_docx(args.doc)
    modules = load_site(args.site)

    lesson_index = {}
    for mi, mod in enumerate(modules):
        for les in mod["lessons"]:
            lesson_index[les["lesson_number"]] = (mi, mod, les)

    changes = []
    applied = 0

    items = docx_items(doc, comments)
    per_lesson = {}
    for it in items:
        per_lesson.setdefault(it["lesson"], []).append(it)

    for les_no, dps in per_lesson.items():
        if les_no is None:
            continue  # front matter (instructions page) — never maps to a lesson
        if les_no not in lesson_index:
            for dp in dps:
                changes.append({"type": "unknown-lesson", "lesson": les_no, "text": dp["text"][:200],
                                "comments": dp["comments"]})
            continue
        mi, mod, les = lesson_index[les_no]
        site = site_items(mod, les, video_labels)
        a = []
        for d in dps:
            a.append(d["base"] if d["removed"] else (d["cmp"] if d["style"] in ("SBCSlot", "SBCCheck") else d["text"]))
        b = [t for k, t, raw in site]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                for k in range(i2 - i1):
                    d = dps[i1 + k]
                    has_edit = bool(d["removed"]) or any(r[3] == "ins" for r in d["runs"])
                    if has_edit and site[j1 + k][0] == "p":
                        changes.append({"type": "replace", "module_file": mod["file"],
                                        "lesson": les_no, "old_text": site[j1 + k][1],
                                        "new_text": d["text"],
                                        "new_runs": [(t, bl, it) for t, bl, it, s2 in d["runs"] if s2 != "del"],
                                        "site_index": j1 + k, "confidence": 0.99})
                    elif d["comments"]:
                        changes.append({"type": "comment", "module_file": mod["file"], "lesson": les_no,
                                        "anchor_text": site[j1 + k][1][:160], "comments": d["comments"]})
                continue
            if tag == "replace":
                span = max(i2 - i1, j2 - j1)
                for k in range(span):
                    di, si = i1 + k, j1 + k
                    d = dps[di] if di < i2 else None
                    s = site[si] if si < j2 else None
                    if d and s:
                        ratio = difflib.SequenceMatcher(None, d["base"], s[1]).ratio()
                        has_edit = bool(d["removed"]) or any(r[3] == "ins" for r in d["runs"])
                        if ratio >= 0.92 and not has_edit:
                            continue  # trivial difference
                        if s[0] == "p" and ratio >= 0.5 and has_edit:
                            changes.append({"type": "replace", "module_file": mod["file"],
                                            "lesson": les_no, "old_text": s[1], "new_text": d["text"],
                                            "new_runs": [(t, bl, it) for t, bl, it, s2 in d["runs"] if s2 != "del"],
                                            "site_index": si, "confidence": round(ratio, 2)})
                        else:
                            changes.append({"type": "edit-manual", "module_file": mod["file"],
                                            "lesson": les_no, "site_text": s[1], "docx_text": d["text"],
                                            "removed": d["removed"], "confidence": round(ratio, 2)})
                    elif d:
                        changes.append({"type": "insert", "module_file": mod["file"], "lesson": les_no,
                                        "new_text": d["text"]})
                    elif s:
                        changes.append({"type": "site-delete", "module_file": mod["file"],
                                        "lesson": les_no, "site_text": s[1][:200]})
            elif tag == "insert":
                for k in range(i1, i2):
                    changes.append({"type": "insert", "module_file": mod["file"], "lesson": les_no,
                                    "new_text": dps[k]["text"]})
            elif tag == "delete":
                for k in range(j1, j2):
                    changes.append({"type": "site-delete", "module_file": mod["file"], "lesson": les_no,
                                    "site_text": site[k][1][:200]})

    # ---- report ----
    os.makedirs(args.out, exist_ok=True)
    md = ["# SBC work-document change report", ""]
    counts = {}
    for c in changes:
        counts[c["type"]] = counts.get(c["type"], 0) + 1
    md.append("Totals: " + ", ".join(f"**{k}** {v}" for k, v in sorted(counts.items())))
    md.append("")
    cur = None
    for c in changes:
        key = f"{c.get('module_file','?')} · Lesson {c.get('lesson','?')}"
        if key != cur:
            md.append(f"## {key}")
            cur = key
        if c["type"] == "replace":
            md.append(f"- **REPLACE** ({c['confidence']}):")
            md.append(f"  - site: {c['old_text'][:400]}")
            md.append(f"  - docx: {c['new_text'][:400]}")
        elif c["type"] == "insert":
            md.append(f"- **INSERT** new paragraph: {c['new_text'][:400]}")
        elif c["type"] == "edit-manual":
            md.append(f"- **MANUAL EDIT** ({c['confidence']}):")
            md.append(f"  - site: {c['site_text'][:400]}")
            md.append(f"  - docx: {c['docx_text'][:400]}")
            if c.get("removed"):
                md.append(f"  - removed: {c['removed'][:250]}")
        elif c["type"] == "comment":
            for cm in c["comments"]:
                md.append(f"- **COMMENT** [{cm['author']}]: {cm['text']} (on: {c['anchor_text'][:160]})")
        elif c["type"] == "site-delete":
            md.append(f"- **DELETED ON SITE?** {c['site_text'][:200]}")
        elif c["type"] == "unknown-lesson":
            md.append(f"- **UNKNOWN LESSON** {c['lesson']}: {c['text'][:200]}")
    open(os.path.join(args.out, "changes-report.md"), "w").write("\n".join(md))
    json.dump(changes, open(os.path.join(args.out, "changes.json"), "w"), indent=1, ensure_ascii=False)

    if args.apply:
        by_file = {}
        for c in changes:
            if c["type"] == "replace" and c["confidence"] >= 0.8:
                by_file.setdefault(c["module_file"], []).append(c)
        for fname, cs in by_file.items():
            path = os.path.join(args.site, fname)
            htmltxt = open(path, encoding="utf-8").read()
            for c in sorted(cs, key=lambda x: -x["confidence"]):
                old_plain = norm(c["old_text"])
                done = False
                for m in re.finditer(r"<p[^>]*>(.*?)</p>", htmltxt, re.S):
                    if norm(plain(m.group(1))) == old_plain:
                        new_inner = runs_to_html(c["new_runs"])
                        htmltxt = htmltxt[:m.start(1)] + new_inner + htmltxt[m.end(1):]
                        applied += 1
                        done = True
                        break
                if not done:
                    c["apply"] = "failed"
            open(path, "w", encoding="utf-8").write(htmltxt)
    print(f"changes: {len(changes)} | applied to site: {applied}")
    print(f"report: {os.path.join(args.out, 'changes-report.md')}")


if __name__ == "__main__":
    main()
