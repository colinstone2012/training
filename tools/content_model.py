"""Shared model for the SBC course content pipeline.

Parses the course HTML (m0.html..m9.html) into ordered content elements and
provides the docx conventions used by content_export.py / content_ingest.py.

Conventions (established in the team work document):
  - Heading1  : "Module N - " + italic module title
  - Heading2  : "Lesson N.M — Title  ≈ N min"   (two spaces before ≈)
  - SBCSlot   : "CLUB MEDIA SLOT · <slot text> · Drive: <drive label>"
  - SBCCheck  : gold box, "LABEL » text"
  - SBCDiagram: "DIAGRAM D<mod>.<les>-<n> — Drive: <label> — the drawing below;
                 don't delete this line" followed by a centred preview image
  - ListBullet: "»» " prefix renders the gold chevron on the site
  - Numbered steps: literal "1." text (never Word auto-numbering)
  - Bold/italic runs survive the round trip (bold -> <strong>, italic -> <em>)
"""
import html as htmlmod
import json
import re

MODULE_FILES = [f"m{i}.html" for i in range(11)]


def decode(text):
    return htmlmod.unescape(text)


def strip_inline(html):
    """Remove tags that carry no round-trippable content."""
    html = re.sub(r"<code>\s*\[VERIFY:[^<]*?</code>", "", html)
    html = re.sub(r"<span[^>]*>\s*</span>", "", html)
    html = re.sub(r"<br\s*/?>", " ", html)
    return html


def inline_runs(html):
    """Tokenise inline HTML -> [(text, bold, italic, code)]."""
    runs = []
    s = strip_inline(html)
    tokens = re.split(r"(</?(?:strong|b|em|i|code|span|a)\b[^>]*>)", s)
    bold = italic = code = 0
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("</"):
            tag = tok[2:].split(" ")[0].split(">")[0]
            if tag in ("strong", "b"):
                bold = max(0, bold - 1)
            elif tag in ("em", "i"):
                italic = max(0, italic - 1)
            elif tag == "code":
                code = max(0, code - 1)
        elif tok.startswith("<"):
            tag = tok[1:].split(" ")[0].split(">")[0]
            if tag in ("strong", "b"):
                bold += 1
            elif tag in ("em", "i"):
                italic += 1
            elif tag == "code":
                code += 1
            else:
                # unrecognized (block) tag — keep its inner text instead of dropping it
                txt = decode(re.sub(r"<[^>]+>", " ", tok))
                txt = re.sub(r"\s+", " ", txt)
                if txt.strip():
                    runs.append((txt + " ", bool(bold), bool(italic), bool(code)))
        else:
            txt = decode(re.sub(r"<[^>]+>", " ", tok))
            txt = re.sub(r"\s+", " ", txt)
            if txt.strip() or txt == " ":
                runs.append((txt, bool(bold), bool(italic), bool(code)))
    return runs


def chev_item(li):
    """Normalise a chevron list item: strip any existing chevron marker, add »»."""
    li = re.sub(r'^\s*(<span class="chev">[^<]*</span>\s*|»»\s*|»\s*)', "", li)
    return "»» " + plain(li)


def plain(html):
    out = "".join(t for t, b, i, c in inline_runs(html))
    return re.sub(r"\s+", " ", out).strip()


TOKEN_RE = re.compile(
    r"(<div class=\"slot\">.*?</div>)"
    r"|(<div class=\"check\">.*?</div>)"
    r"|(<table>.*?</table>)"
    r"|(<h3[^>]*>.*?</h3>)"
    r"|(<ul class=\"chevlist\">.*?</ul>)"
    r"|(<ul>.*?</ul>)"
    r"|(<ol>.*?</ol>)"
    r"|(<div class=\"svgwrap\"><svg.*?</svg></div>)"
    r"|(<figure>.*?</figure>)"
    r"|(<div class=\"svgwrap\"><img[^>]*></div>)"
    r"|(<div class=\"tilegrid\">.*?</div>)"
    r"|(<p[^>]*>.*?</p>)",
    re.S,
)


def lesson_tokens(lesson_html):
    """Ordered (kind, raw) content tokens inside one lesson section."""
    out = []
    pos = 0
    for m in TOKEN_RE.finditer(lesson_html):
        if m.start() < pos:  # nested/overlapping match — skip
            continue
        pos = m.end()
        raw = m.group(0)
        kind = ("slot" if m.group(1) else "check" if m.group(2) else
                "table" if m.group(3) else "h3" if m.group(4) else
                "chevlist" if m.group(5) else "ul" if m.group(6) else
                "ol" if m.group(7) else "svgdiagram" if m.group(8) else
                "figure" if m.group(9) else "diagram" if m.group(10) else
                "tilegrid" if m.group(11) else "p")
        out.append((kind, raw))
    return out


LESSON_OPEN_RE = re.compile(
    r'<section class="lesson"[^>]*?id="([^"]*)"[^>]*><h2>Lesson ([\d.]+) — (.*?)<span class="mins">([^<]*)</span></h2>',
    re.S,
)


def parse_module(path):
    """One module file -> {module_number, module_title, intro, lessons[]}.

    lessons[] = {lesson_number, title, mins, tokens}
    """
    html = open(path, encoding="utf-8").read()
    title_m = re.search(r"<title>SBC Skipper - Module (\d+) - ([^<]+)</title>", html)
    mod_no = title_m.group(1) if title_m else "?"
    mod_title = title_m.group(2) if title_m else ""

    intro = ""
    mi = re.search(r'<div class="modintro">(.*?)</div>', html, re.S)
    if mi:
        paras = re.findall(r"<p[^>]*>(.*?)</p>", mi.group(1), re.S)
        paras = [p for p in paras if not re.search(r"of \d+", p) or len(p) > 400]
        intro = " ".join(paras)

    lessons = []
    opens = list(LESSON_OPEN_RE.finditer(html))
    for k, m in enumerate(opens):
        seg_start = m.end()
        seg_end = opens[k + 1].start() if k + 1 < len(opens) else len(html)
        seg = html[seg_start:seg_end]
        minis = re.findall(r'<section class="quiz mini".*?</section>', seg, flags=re.S)
        if minis:
            seg = re.sub(r'<section class="quiz mini".*?</section>', '', seg, flags=re.S)
        cut = seg.find("</section>")
        if cut >= 0:
            seg = seg[:cut]
        lessons.append({
            "onepage": "data-onepage" in m.group(0),
            "lesson_number": m.group(2),
            "title": decode(m.group(3)).strip(),
            "mins": decode(m.group(4)).replace("≈", "").strip(),
            "tokens": lesson_tokens(seg),
            "miniquiz": minis,
        })
    return {"module_number": mod_no, "module_title": decode(mod_title).strip(),
            "file": os.path.basename(path), "intro": plain(intro), "lessons": lessons}


import os  # noqa: E402  (used above in parse_module)


def load_drive_labels(path):
    """drive_labels.json -> {videos: {slot_id: label}, images: {basename: label}}"""
    data = json.load(open(path, encoding="utf-8"))
    vids, imgs = {}, {}
    for label in data.get("videos", []):
        m = re.match(r"([MS]\dN?-\d\d)", label)
        if m:
            vids[m.group(1)] = label
    for label in data.get("images", []):
        imgs[label] = label
    return vids, imgs


def slot_drive_ref(slot_text, video_labels):
    m = re.search(r"([MS]\dN?-\d\d)", slot_text)
    if m and m.group(1) in video_labels:
        return f" · Drive: {video_labels[m.group(1)]}"
    return ""
