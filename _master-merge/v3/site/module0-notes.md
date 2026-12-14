# Module 0 rebuild notes — 14 Dec merged master → m0.html

## (a) Adopted team deltas
- **M0.2 kill cord (flagged conflict #30, team wording wins).** Adopted the merged
  master's team wording; dropped the live-site sentence "Keep it connected
  whenever the engine is running."
  - Final site text: "**Kill cord:** the safety lanyard clipped to the kill
    switch and the boat key. If it pulls free, the engine stops."
  - The 12-10 fix-list side of #30 ("…Keep it connected whenever the engine is
    running. If not placed correctly an alarm will sound and the engine will not
    start when turning the key") is NOT applied. The alarm/no-start detail is
    still covered in Lesson 1.2 step 1 (conflict #61, also team wording).

## (b) Flagged conflict paragraphs adopted
- **#30 (changed-both-sides)** — team: "»» Kill cord: the safety lanyard clipped
  to the kill switch and the boat key. If it pulls free, the engine stops."
  12-10: same + "Keep it connected whenever the engine is running. If not placed
  correctly an alarm will sound and the engine will not start when turning the
  key." → Team adopted.
- No other conflict-report paragraph falls in module 0. (Intro, 0.1 and the rest
  of 0.2 match the live site verbatim.)

## (c) Residue excluded / repaired
- None found in module 0. The merged-mods/module0.txt export for M0 is clean:
  no `(wrong information)`, no session-note sentences, no `[BOX]` prefixes, no
  mechanical merge damage.
- Doc's plain "glossary" reference kept as the live site's
  `[glossary](glossary.html)` link (formatting, not wording).

## (d) Open questions for Colin
- None for module 0. (If it ever matters: the doc's 0.2 intro is otherwise
  identical to the live site, so the glossary link is the only formatting call.)

## Verification
- `site_apply.py apply` → "applied 3 sections to /root/training-new/m0.html".
- Lesson count before and after: **2** (parse_module).
- m0.html contains the adopted kill-cord wording; zero occurrences of the
  dropped sentence; no `**`, `[[`, `[COLIN:`, `[VERIFY` residue in the HTML.
- Quiz JSON: module 0 is an acknowledgement module with no quiz — no quiz array
  exists in m0.html, so no quiz edits were needed.
- [[K1]] media slot placed once; no [[Kn DROP]].
