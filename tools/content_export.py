"""Export the SBC course (m0.html..m9.html) to the team's editable work docx.

Usage:
  python3 tools/content_export.py --site /path/to/repo \
      --labels /path/to/drive_labels.json \
      --template /path/to/previous-editable.docx \
      --out /path/to/SBC-Skipper-Course-content.docx \
      [--map-out /path/to/diagram_map.json]

Conventions follow the established team document (see tools/content_model.py).
The previous editable docx is used as the style template: styles.xml,
numbering.xml, theme, settings are reused so the document looks identical.
"""
import argparse
import json
import os
import re
import sys
import zipfile
import html as htmlmod

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_model import MODULE_FILES, inline_runs, parse_module, load_drive_labels, decode, plain, chev_item  # noqa: E402

try:
    import cairosvg
    HAS_CAIRO = True
except ImportError:
    HAS_CAIRO = False

EMU_PER_PX = 9525
MAX_W_EMU = 5486400  # ~5.76 in, matches the template's drawings

import html as _htmlmod


def esc_xml(t):
    return _htmlmod.escape(t, quote=False)


ESC = esc_xml


def runs_xml(runs, preserve=True):
    """[(text, bold, italic, code)] -> w:r XML."""
    out = []
    for text, bold, italic, code in runs:
        rpr = ""
        if bold:
            rpr += "<w:b/>"
        if italic:
            rpr += "<w:i/>"
        if code:
            rpr += '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>'
        rpr = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
        sp = ' xml:space="preserve"' if preserve else ""
        out.append(f'<w:r>{rpr}<w:t{sp}>{ESC(text)}</w:t></w:r>')
    return "".join(out)


def para(style, runs, shd=None, border_left=False, jc=None):
    ppr = f'<w:pPr><w:pStyle w:val="{style}"/>'
    if shd:
        ppr += f'<w:shd w:val="clear" w:fill="{shd}"/>'
    if border_left:
        ppr += '<w:pBdr><w:left w:val="single" w:sz="18" w:space="4" w:color="EAB965"/></w:pBdr>'
    if jc:
        ppr += f'<w:jc w:val="{jc}"/>'
    ppr += "</w:pPr>"
    return f"<w:p>{ppr}{runs_xml(runs)}</w:p>"


class DocBuilder:
    """Assembles document.xml + media parts + rels."""

    def __init__(self, template_path):
        self.tz = zipfile.ZipFile(template_path)
        self.names = self.tz.namelist()
        self.doc = self.tz.read("word/document.xml").decode("utf-8")
        m = re.search(r"(<w:document[^>]*>)", self.doc)
        self.doc_open = m.group(1)
        m = re.search(r"<w:sectPr.*?</w:sectPr>", self.doc, re.S)
        self.sectpr = m.group(0) if m else ""
        self.body = []
        self.media = []       # (media_name, bytes, ext)
        self.rel_map = {}     # image abspath -> rId
        self.media_rid = {}   # media_name -> rId
        self._rid = 100       # start high to avoid template collisions

    def add_image(self, path):
        """Embed an image file; returns (rId, cx, cy)."""
        key = os.path.abspath(path)
        if key in self.rel_map:
            rid = self.rel_map[key]
        else:
            self._rid += 1
            rid = f"rId{self._rid}"
            ext = os.path.splitext(path)[1].lower().lstrip(".")
            name = f"word/media/dwg{self._rid}.{ext}"
            self.media.append((name, open(path, "rb").read(), ext))
            self.media_rid[name] = rid
            self.rel_map[key] = rid
        from PIL import Image
        with Image.open(path) as im:
            w, h = im.size
        cx, cy = w * EMU_PER_PX, h * EMU_PER_PX
        if cx > MAX_W_EMU:
            cy = int(cy * MAX_W_EMU / cx)
            cx = MAX_W_EMU
        return rid, cx, cy

    def image_para(self, path):
        rid, cx, cy = self.add_image(path)
        name = os.path.basename(path)
        return (
            '<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
            '<wp:inline xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="0" name="{name}"/>'
            '<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
            '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic><pic:nvPicPr><pic:cNvPr id="0" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
        )

    def render(self):
        rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
        rid = 0
        keep = ["styles.xml", "numbering.xml", "theme/theme1.xml", "settings.xml",
                "fontTable.xml", "webSettings.xml"]
        for part in keep:
            if f"word/{part}" in self.names:
                rid += 1
                rels.append(f'<Relationship Id="rId{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/{part.split(".")[0]}" Target="{part}"/>')
        for media_name, _, ext in self.media:
            rels.append(f'<Relationship Id="{self.media_rid[media_name]}" '
                        f'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                        f'Target="media/{os.path.basename(media_name)}"/>')
        rels.append("</Relationships>")
        doc = (self.doc_open + "<w:body>" + "".join(self.body) + self.sectpr + "</w:body></w:document>")
        return doc, "".join(rels)


def svg_to_png(svg_text, out_png, scale=2.0):
    if not HAS_CAIRO:
        return False
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg_text.encode("utf-8"), write_to=out_png,
                         scale=scale, background_color="#EFEAE0")
        return True
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True)
    ap.add_argument("--labels", required=True, help="drive_labels.json")
    ap.add_argument("--template", required=True, help="previous editable docx (style source)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--map-out", default=None, help="diagram_map.json output")
    args = ap.parse_args()

    video_labels, image_labels = load_drive_labels(args.labels)
    b = DocBuilder(args.template)
    body = b.body  # append through the builder so render() sees everything
    diagram_map = {}

    # ---- instruction page (regenerated, same conventions) ----
    body.append(para("Heading1", [("SBC Skipper — The Complete Course", False, False, False)]))
    body.append(para("BodyText", [(
        "Learning content for team editing — the multiple-choice tests are NOT in this "
        "document and are not affected by it.", False, False, False)]))
    body.append(para("BodyText", [(
        "How to edit this document", True, False, False)]))
    for tip in [
        "Edit the words freely — bold (Ctrl+B) and italic are preserved when this is loaded back into the site.",
        'Use Track Changes (Review > Track Changes) — insertions and deletions come back to Colin automatically.',
        'Keep every "Lesson 2.1 —" heading prefix and the "≈ N min" bit — the site uses them to know which lesson is which.',
        'Shaded gold boxes are the Knowledge checks shown in the app. The CAPITALISED label before " » " is the box title — you can change the label or the text, keep the " » " separator.',
        'Grey technical lines are not prose: "CLUB MEDIA SLOT" lines carry the video ID and the Drive file name — leave them alone; "DIAGRAM" lines name the Drive image used under each preview — leave the file name alone.',
        "Numbered steps are typed as plain \"1.\" text on purpose. Do NOT use Word's automatic numbered lists — their numbers are invisible to the loader and would be lost.",
        'Bullet lists are fine. A bullet starting with "»» " renders on the site with the gold chevron — keep the »» if you want that look.',
    ]:
        body.append(para("ListBullet", [(tip, False, False, False)]))
    body.append(para("BodyText", [(
        "Generated from the live site on 8 December 2026 — it includes every change to date.",
        False, False, False)]))

    # ---- modules ----
    for fname in MODULE_FILES:
        path = os.path.join(args.site, fname)
        if not os.path.exists(path):
            continue
        mod = parse_module(path)
        body.append(para("Heading1", [
            (f"Module {mod['module_number']} - ", False, False, False),
            (mod["module_title"], False, True, False)]))
        if mod["intro"]:
            body.append(para("BodyText", [(mod["intro"], False, False, False)]))
        body.append(para("SBCSlot", [("――――――――――――――――――――――――――――――――――――――――", False, False, False)]))

        for les in mod["lessons"]:
            diag_seq = 0
            body.append(para("Heading2", [(
                f"Lesson {les['lesson_number']} — {les['title']}  ≈ {les['mins']}",
                False, False, False)]))
            for kind, raw in les["tokens"]:
                if kind == "slot":
                    text = decode(re.search(r'<span class="slot-body">([^<]*)</span>', raw).group(1))
                    ref = ""
                    m = re.search(r"([MS]\dN?-\d\d)", text)
                    if m and m.group(1) in video_labels:
                        ref = f" · Drive file: {video_labels[m.group(1)]}"
                    body.append(para("SBCSlot", [(f"CLUB MEDIA SLOT · {text}{ref}", False, False, False)]))
                elif kind == "check":
                    label_m = re.search(r'<span class="check-tag">([^<]*)</span>', raw)
                    label = decode(label_m.group(1)).replace("»", "").strip() if label_m else "CHECK"
                    rest = raw.split("</span>", 1)[1] if "</span>" in raw else raw
                    rest = plain(rest)
                    body.append(para("SBCCheck", [
                        (f"{label} » ", True, False, False),
                        (rest, False, False, False)],
                        shd="F7F4E9", border_left=True))
                elif kind == "p":
                    if "of 9" in raw and "SBC Skipper ·" in raw:
                        continue
                    runs = inline_runs(raw)
                    if not runs:
                        continue
                    body.append(para("BodyText", runs))
                elif kind == "h3":
                    body.append(para("BodyText", [(plain(raw), True, False, False)]))
                elif kind == "chevlist":
                    for item in re.findall(r"<li[^>]*>(.*?)</li>", raw, re.S):
                        runs = inline_runs(chev_item(item)[3:])
                        runs.insert(0, ("»» ", False, False, False))
                        body.append(para("ListBullet", runs))
                elif kind == "ul":
                    for item in re.findall(r"<li[^>]*>(.*?)</li>", raw, re.S):
                        body.append(para("ListBullet", inline_runs(item)))
                elif kind == "ol":
                    for n, item in enumerate(re.findall(r"<li[^>]*>(.*?)</li>", raw, re.S), 1):
                        runs = inline_runs(item)
                        runs.insert(0, (f"{n}. ", False, False, False))
                        body.append(para("BodyText", runs))
                elif kind in ("diagram", "figure", "svgdiagram", "tilegrid"):
                    imgs = re.findall(r'<img src="(img/[^"]+)"([^>]*)>', raw)
                    if kind == "svgdiagram":
                        svg_text = re.search(r"<svg.*?</svg>", raw, re.S).group(0)
                        diag_seq += 1
                        did = f"D{mod['module_number']}.{les['lesson_number']}-{diag_seq}"
                        png = f"/tmp/sbc/svgpng/{did}.png"
                        os.makedirs("/tmp/sbc/svgpng", exist_ok=True)
                        label = ""
                        ok = svg_to_png(svg_text, png)
                        if ok and os.path.basename(png) in image_labels:
                            label = image_labels[os.path.basename(png)]
                        diagram_map[did] = {"site": "SVG (inline)", "drive": label}
                        body.append(para("SBCDiagram", [(
                            f"DIAGRAM {did} — Drive: {label or '(site drawing)'} — the drawing below; don't delete this line",
                            False, False, False)]))
                        if ok:
                            body.append(b.image_para(png))
                        else:
                            body.append(para("BodyText", [(plain(raw), False, False, False)]))
                        continue
                    for src, attrs in imgs:
                        base = os.path.basename(src)
                        diag_seq += 1
                        did = f"D{mod['module_number']}.{les['lesson_number']}-{diag_seq}"
                        label = image_labels.get(base, base)
                        alt = re.search(r'alt="([^"]*)"', attrs)
                        alt = decode(alt.group(1))[:200] if alt else ""
                        diagram_map[did] = {"site": src, "drive": label}
                        body.append(para("SBCDiagram", [(
                            f"DIAGRAM {did} — Drive: {label} — the drawing below; don't delete this line",
                            False, False, False)]))
                        full = os.path.join(args.site, src)
                        if os.path.exists(full):
                            body.append(b.image_para(full))
                        elif alt:
                            body.append(para("BodyText", [(alt, False, False, False)]))
                elif kind == "table":
                    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", raw, re.S)
                    cells_rows = [re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S) for r in rows]
                    ncols = max(len(r) for r in cells_rows) if cells_rows else 1
                    width = int(8640 / max(1, ncols))
                    tbl = ['<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:type="auto" w:w="0"/>'
                           '<w:jc w:val="center"/><w:tblLook w:firstColumn="1" w:firstRow="1" w:lastColumn="0" '
                           'w:lastRow="0" w:noHBand="0" w:noVBand="1" w:val="04A0"/></w:tblPr><w:tblGrid>']
                    tbl += [f'<w:gridCol w:w="{width}"/>' for _ in range(ncols)] + ["</w:tblGrid>"]
                    for ri, cells in enumerate(cells_rows):
                        tbl.append("<w:tr>")
                        for ci in range(ncols):
                            cell = cells[ci] if ci < len(cells) else ""
                            shd = '<w:pPr><w:shd w:val="clear" w:fill="EFEAE0"/></w:pPr>' if ri == 0 else ""
                            runs = [(t, True if ri == 0 else b, i, c)
                                    for (t, b, i, c) in inline_runs(cell)]
                            tbl.append(f'<w:tc><w:tcPr><w:tcW w:type="dxa" w:w="{width}"/></w:tcPr>'
                                       f'<w:p>{shd}{runs_xml(runs)}</w:p></w:tc>')
                        tbl.append("</w:tr>")
                    tbl.append("</w:tbl>")
                    body.append("".join(tbl))
            body.append(para("SBCSlot", [("――――――――――――――――――――――――――――――――――――――――", False, False, False)]))

    # ---- assemble package ----
    doc_xml, rels_xml = b.render()
    out_parts = {}
    tz = zipfile.ZipFile(args.template)
    for name in tz.namelist():
        if name in ("word/document.xml", "word/_rels/document.xml.rels"):
            continue
        if name.startswith("word/media/"):
            continue
        out_parts[name] = tz.read(name)
    out_parts["word/document.xml"] = doc_xml.encode("utf-8")
    out_parts["word/_rels/document.xml.rels"] = rels_xml.encode("utf-8")
    for media_name, data, ext in b.media:
        out_parts[media_name] = data
    if args.map_out:
        json.dump(diagram_map, open(args.map_out, "w"), indent=1)
    with zipfile.ZipFile(args.out, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, data in out_parts.items():
            zf.writestr(name, data)
    print(f"written {args.out} | media parts: {len(b.media)} | diagram map: {len(diagram_map)}")


if __name__ == "__main__":
    main()
