# Module 7 — Out on the Gulf (m7.html) — 14 Dec merge audit

Applied via `site_apply.py apply` (9 sections). Lesson count unchanged: **8** (before and after).
All 9 `[[Kn]]` blocks placed (media slot in 7.2–7.8; refresher link 7.2 `[[K2]]`); none dropped.

## (a) Adopted team deltas

- **7.4 — new HPA plotter-alert bullet** (first bullet in the lesson):
  "»» The Plotter will show you with an alert when in a HPA (high protection area) — it will
  specifically let you know that it's a no fishing area out in the Gulf. Check the plotter for a
  “HPA - No Fishing” message before casting a line."
  The line was complete in `/tmp/merged-mods/module7.txt` (no truncation), so it was adopted in full.
  Mechanical repairs only: `its` → `it's`; the run-on "…area) it will…" split with an em dash, and
  "check the plotter…" recased as its own sentence. No wording invented.
- **7.6 — whale/orca distance bullet** (new to the site; flagged conflict #741, see below):
  "»» Keep at least 50 m from whales and orca; follow species-specific and local restrictions,
  including rules for juveniles. If in doubt stop."

## (b) Flagged conflict paragraphs adopted

- **#741** (7.6 whales) — **team wording adopted:**
  - Team (merged master): "»» Keep at least 50 m from whales and orca; follow species-specific
    and local restrictions, including rules for juveniles. If in doubt stop."
  - Live site: no corresponding bullet at all (live jumped from "never chase, encircle or block"
    straight to seabirds), so adoption adds the bullet rather than replacing wording.
  No other flagged-conflict paragraph IDs fall in Module 7.

## (c) Residue excluded / repaired

- No editorial residue ("(wrong information)", "This needs to be re written", session-note
  sentences) appears anywhere in the merged Module 7 text — nothing to delete.
- 7.6 opening sentence: the doc's opening ("…the Gulf and SBC members see them often.") was lost
  in the merge per the assignment; **kept the live site opening** with the resident dolphins /
  Bryde's-whales care sentence. Doc version recorded as open question below.
- 7.7 module references: doc carries plain "(Module 5.6)" etc.; kept the live in-page links
  (`[Module 5.6](m5.html#m5-5-6)` etc.) — formatting is not wording.
- Chevron/bold ordering: doc has `**»» Marine reserves…**` and `**»» Seasickness:**`; kept the
  live `»» **…**` formatting.
- Curly quotes in the HPA bullet (“HPA - No Fishing”) kept as in the doc.

## (d) Open questions for Colin

1. **7.6 opening sentence** — the doc's opening was lost in the merge; the live site carries the
   richer sentence ("…the Gulf, which has resident dolphins, orca and Bryde's whales. Take extra
   care with Bryde's whales: they surface low and slow and are easy to hurt."). Kept live. If the
   team intended the shorter doc opening, it should be restored deliberately.
2. **HPA bullet wording** — adopted as-is apart from mechanical fixes; the sentence construction
   ("will show you with an alert when in a HPA… it will specifically let you know") is rough.
   Confirm the intended final wording, and whether the plotter alert text really reads
   “HPA - No Fishing”.
3. **Quiz** — m7.html has no quiz question JSON; the quiz section is the "Quiz coming — questions
   are being rebuilt" placeholder. Nothing to audit against the adopted text (zero `"stem"`
   occurrences). No ids/count change.
4. The assignment's two live note paragraphs ("The booking member must be aboard and in charge"
   came from the ChatGPT draft…; "placeholder for the local hazards list…") do **not** exist in
   m7.html — searched for "ChatGPT", "placeholder for the local hazards", "NOTE": no matches.
   Nothing carried; no doc text resolves them.

## Checks run

- `apply` → "applied 9 sections to /root/training-new/m7.html".
- `parse_module('/root/training-new/m7.html')` → 8 lessons (same as before).
- HTML contains the adopted HPA bullet and the #741 whale bullet verbatim.
- No `**`, `[[`, `[COLIN:`, `[VERIFY` remaining in m7.html.
