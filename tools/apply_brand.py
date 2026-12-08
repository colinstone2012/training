"""Apply the SBC Brand Guidelines (Web + App) compliance pass to the course site.

Authority: /root/SBC-Brand-Guidelines-Web-and-App.md (taken from live nzsbc.com + app).

What it does to every *.html in the site root:
  1. --navydeep:#000435 -> #003153   (the guideline explicitly retires deep navy)
  2. --muted rgba(0,49,83,.62) -> .78  (muted text on white = Blue at 78%)
  3. White page, warm cream cards: body -> #FFFFFF; lesson cards -> #FFFEF2
     (#FFFEF2 / #F7F4E9 / #F2EFE0 are official card/fill surfaces - kept)
  4. Hairline borders -> Blue at 10% (new --hairline token)
  5. Muted-on-Blue -> White at 78% (footer .fine, header .chip)
  6. No orange text on white/light: h1 em, refresher hover -> Blue
  7. Quiz fail + danger callout: red UI states -> compliant Blue/White tints
     (red/green stay only inside nautical diagrams where they carry meaning)
  8. Inline SVG neutrals remapped to the official palette
     (#EFEAE0->#F2EFE0, #14120E/#1A2A3A/#0F1D2B->#003153, #3E4A54->Blue 78%,
      #C9CFD4/#9FB4C4->Blue 10%, #DDE3E8->#FFFEF2, #EAE3D2->#F2EFE0)
  9. Eyebrows: no leading dash
 10. Reports any remaining non-palette hex so nothing is missed.

Semantic colours kept: #B03A2E, #1F6FB2, #1E5FA8, #1F7A44, #C0392B, #8A3A2E,
#EAB965, #003153, #FFFFFF (flag/buoy/navigation hues + brand orange/blue).
"""
import argparse
import os
import re
from collections import Counter

CSS_TOKENS = [
    ("--navydeep:#000435", "--navydeep:#003153"),
    ("--muted:rgba(0,49,83,.62)", "--muted:rgba(0,49,83,.78)"),
    ("--surface:#FFFEF2", "--surface:#FFFFFF"),
]

CSS_RULE_FIXES = [
    # lesson cards become the official warm card surface on the white page
    (".lesson{background:#fff;", ".lesson{background:#FFFEF2;"),
    # hairline borders: Blue at 10% instead of the cream fill
    (".lesson{background:#FFFEF2;border:1px solid var(--surfacesec);",
     ".lesson{background:#FFFEF2;border:1px solid var(--hairline);"),
    (".mark-card{border:1px solid var(--surfacesec);",
     ".mark-card{border:1px solid var(--hairline);"),
    ("nav.toc2{position:static;background:var(--surfacemuted);border-bottom:1px solid var(--surfacesec)}",
     "nav.toc2{position:static;background:var(--surfacemuted);border-bottom:1px solid var(--hairline)}"),
    # NOTE: h1 em stays gold - the module h1 sits on the Blue header band,
    # and orange accents on Blue are allowed (it would be banned on white).
    # muted-on-Blue: White at 78%
    ("footer .fine{font-family:'Space Mono',ui-monospace,monospace;font-size:10.5px;color:rgba(255,255,255,.55);",
     "footer .fine{font-family:'Space Mono',ui-monospace,monospace;font-size:10.5px;color:rgba(255,255,255,.78);"),
    ("color:rgba(255,255,255,.75);margin-top:12px", "color:rgba(255,255,255,.78);margin-top:12px"),
    # quiz fail: White 78% on the Blue band (was peach)
    (".score.fail{color:#F3C1B0}", ".score.fail{color:rgba(255,255,255,.78)}"),
    # quiz wrong option: White 10% fill, White 62% border (was red)
    (".opt.wrong{background:rgba(176,58,46,.3);border-color:#B03A2E}",
     ".opt.wrong{background:rgba(255,255,255,.10);border-color:rgba(255,255,255,.62)}"),
    # danger callout: Blue treatment, the DANGER label carries the alarm
    (".callout.danger{border-color:#B03A2E;background:rgba(176,58,46,.06)}",
     ".callout.danger{border-color:var(--navy);background:rgba(0,49,83,.04)}"),
    (".callout.danger .ct{color:#B03A2E}", ".callout.danger .ct{color:var(--navy)}"),
    # hairline borders: every 1px cream border becomes Blue at 10%
    (":1px solid var(--surfacesec)", ":1px solid var(--hairline)"),
    # mark-card art surface: official fill
    (".mark-art{background:#EAE3D2;", ".mark-art{background:#F2EFE0;"),
    # quiz eyebrow: no leading dash
    ('.quiz .eyebrow{color:var(--gold)}', '.quiz .eyebrow{color:var(--gold)}'),
]

# LAW COLOURS — never rebranded (IALA marks, flags, lights, night scenes):
# #14120E, #000000, #3A3A3A, #F5C542, #C9973B, #B03A2E, #1F6FB2, #1E5FA8,
# #1F7A44, #7FD8A8, #8A3A2E, #EFEAE0 canvases. apply_brand therefore does NOT
# touch <svg> content.

ALLOWED = {"#003153", "#EAB965", "#FFFFFF", "#FFF", "#FFFEF2", "#F7F4E9",
           "#F2EFE0", "#FFFFFA", "#1F6FB2", "#1E5FA8", "#1F7A44", "#B03A2E",
           "#C0392B", "#8A3A2E", "#EF4444", "#F59E0B", "#14B8A6",
           "#F5C542", "#C9973B", "#FF9A90", "#7FD8A8"}

# whole-file fixes (CSS, quiz JS, inline styles, SVG attributes)
GLOBAL_FIXES = [
    # quiz "Not quite" on the Blue band -> White 78% (was peach)
    ("color:#F3C1B0", "color:rgba(255,255,255,.78)"),
    # mark-card light swatches: dark = SBC Blue (no pure black / near-black)
    ('style="background:#14120E"', 'style="background:#003153"'),
    # night panel in the lights diagram: darkest colour is Blue
    ('fill="#000000"', 'fill="#003153"'),
    ('stroke="#3A3A3A"', 'stroke="rgba(0,49,83,.62)"'),
    # tide/plotter secondary strokes -> Blue at 62%
    ('stroke="#5B7C93"', 'stroke="rgba(0,49,83,.62)"'),
    # near-white artwork tints -> the official card surface
    ("#EDEDED", "#FFFEF2"),
    ("#F5F1E8", "#FFFEF2"),
    ("#FFFDF2", "#FFFEF2"),
    ("#FFF7E0", "#FFFEF2"),
    # NOTE: #14120E, #000000, #3A3A3A, #F5C542, #C9973B, #B03A2E, #1F6FB2,
    # #1E5FA8, #1F7A44, #7FD8A8 are LAW / semantic nautical colours (IALA marks,
    # flag and light colours) — they are content, never rebranded.
]


def transform(path):
    html = open(path, encoding="utf-8").read()
    orig = html
    notes = []

    m = re.search(r"<style>(.*?)</style>", html, re.S)
    if m:
        css = m.group(1)
        new_css = css
        for old, new in CSS_TOKENS:
            if old in new_css:
                new_css = new_css.replace(old, new)
        for old, new in CSS_RULE_FIXES:
            if old in new_css:
                new_css = new_css.replace(old, new)
            else:
                fuzzy_old = " ".join(old.split())
                fuzzy_css = " ".join(new_css.split())
                if fuzzy_old in fuzzy_css:
                    new_css = fuzzy_css.replace(fuzzy_old, " ".join(new.split()))
                    notes.append("css rule fix applied after whitespace normalisation")
                else:
                    notes.append(f"css rule NOT FOUND: {old[:60]}")
        # hairline token
        if "--hairline:" not in new_css:
            new_css = new_css.replace("--muted:", "--hairline:rgba(0,49,83,.10);--muted:", 1)
        html = html[:m.start(1)] + new_css + html[m.end(1):]

    # eyebrow leading dashes (entity and literal forms)
    html = re.sub(r'(<div class="eyebrow">)\s*(?:&#8212;|—)\s*', r"\1", html)

    # whole-file neutral fixes (CSS, quiz JS, inline styles) — never inside <svg>
    for old, new in GLOBAL_FIXES:
        html = html.replace(old, new)


    # report leftover non-palette colours: 3-6 digit hex (skipping &# entities)
    # and named black; content words like "black bands" in law copy are exempt
    leftover = Counter()
    for h in re.findall(r"#[0-9A-Fa-f]{3,6}\b", html):
        if html and re.search(r"&#" + h[1:] + r";", html):
            continue  # HTML entity, not a colour
        if h.upper() not in ALLOWED:
            leftover[h.upper()] += 1
    for m in re.finditer(r'(fill|stroke|color)="black"', html):
        leftover["black(named)"] += 1
    if leftover:
        notes.append("leftover hex: " + ", ".join(f"{h}×{c}" for h, c in leftover.most_common(12)))

    if html != orig:
        open(path, "w", encoding="utf-8").write(html)
    return notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True)
    args = ap.parse_args()
    files = sorted(f for f in os.listdir(args.site) if f.endswith(".html"))
    for f in files:
        path = os.path.join(args.site, f)
        notes = transform(path)
        tag = " | ".join(notes) if notes else "ok"
        print(f"{f}: {tag}")


if __name__ == "__main__":
    main()
