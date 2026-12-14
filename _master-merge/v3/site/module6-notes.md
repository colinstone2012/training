# Module 6 — Anchoring, beaching & overnight · audit (14 Dec merge → site)

Source: `/tmp/merged-mods/module6.txt` vs site baseline `_master-merge/v3/blocks/module6.txt`, per `v3/RULINGS.md`.
Applied with `v2/site_apply.py apply` → `m6.html` (9 sections, apply succeeded). Lesson count before and after: 8.

## (a) Adopted team deltas
- **6.5 step 2**: live "the hull does the work" → doc "the boat does the work" — adopted as instructed (team wording). The rest of the lesson still says "hull doing the work" / "let the hull do the work" in the fouled-anchor paragraph and its knowledge check, because the doc has the same wording there; only step 2 changed.
- **6.6 pickup step 3**: live "never over the propeller" → doc "never near the propeller" — adopted. The doc sentence is complete and coherent, and "near" is the safer, more precise instruction (the hazard is reaching the line close to the propeller, not lifting it "over" it).

## (b) Flagged conflict paragraphs adopted
- None. `~/MERGE-CONFLICT-REPORT-2026-12-14.md` flags 30 paragraphs (#30–#926) across M0–M9; none is in Module 6. No conflict paragraph adopted or quoted against the site.

## (c) Residue excluded / repaired
- **6.1 bold**: doc bolds the whole knot-practice sentence (`**Practise these knots before your first trip, until your hands can tie them without looking. That's the standard at your practical induction.**`); the live site splits it (`**Practise these knots before your first trip,** until…`). The wording is identical either way; kept the live split bold as the sensible normalization (the doc lost the split). No wording change.
- **6.1 chevron/bold damage**: doc's `**»» Bowline:**`, `**»» Clove hitch:**`, `**»» Cleat hitch:**` and `**KNOWLEDGE CHECK »**` prefixes are mechanical merge damage (chevron/check-tag swallowed into bold). Kept site formatting: `»» **Bowline:** …`, plain `KNOWLEDGE CHECK »`.
- **6.1/6.3/6.5/6.6 lost links**: doc flattened `[Lesson 1.7](m1.html#m1-1-7)`, `[Module 7.5](m7.html#m7-7-5)` to plain text. Links restored (formatting is not wording).
- **6.2 lost bullet**: doc dropped the live bullet "A chain counter at the helm so you can see the length deployed." Restored from the site — the club's own chain-counter fact is load-bearing (6.4 step 4 and quiz M5-Q01/M5-Q05 rely on it); its absence looks like export loss, not a team deletion.
- **6.4 lost DANGER callout**: doc's 6.4 has no "Never winch alone" callout. Kept the live `[CALLOUT danger|» DANGER]` block — an entire safety callout disappearing is far more likely export/merge damage than a team edit, and the trip-switch advice matches 6.5 and quiz M5-Q12.
- **6.2 rode paragraph (garbled, NOT flagged)**: doc reads "an all-chain rode (10m of chain and 50m of rode boat),the chain is designed to lie along the seabed… Check the anchors inboard end (the bitter end)…". Per RULINGS this is garbled beyond a mechanical fix and it is not in the conflict report, so no repair was invented: the live sentence kept verbatim ("…an all-chain rode (the chain connecting anchor and boat), which lies along the seabed and holds best. Check the chain's inboard end (the bitter end) is secured…"). See open question 1.
- **Kedging note carried**: the v2 session comment ("Kedging restored from the site… SBC boats don't carry a dinghy, so team to confirm") is an open question already carried in the site. The 14 Dec doc does not resolve it — it carries the identical kedging sentence — so the sentence stays and the question rolls forward. See open question 2.
- No "(wrong information)", "This needs to be re written", `[BOX]`, `>> ` session notes, or stray export artifacts reached the site. No `**`, `[[`, `[COLIN:`, `[VERIFY` remain in m6.html (checked).

## Quiz audit
All 32 bank questions (`M5-Q01`…`M5-Q32`) re-checked against the adopted text; JSON parses, 32 unique ids, same count.
- **M5-Q11** `why` minimally updated: "The hull drives toward the anchor; the windlass only lifts." → "The boat drives toward the anchor; the windlass only lifts." to match adopted 6.5 step 2.
- M5-Q12 keeps "let the hull do the pulling" — matches the retained "hull doing the work" fouled-paragraph wording. No other question touches the changed facts (no quiz item on the pickup-line/propeller step; 5:1, depths, knots, beaching, Harbourmaster rules all unchanged).

## (d) Open questions for Colin
1. **6.2 rode spec**: the 14 Dec doc's garbled version — "an all-chain rode (10m of chain and 50m of rode boat),the chain is desi…" — appears to intend a specific rode spec (10 m chain + 50 m rode?). The site currently says only "all-chain rode (the chain connecting anchor and boat)" with no lengths. If the team wants "10 m of chain and 50 m of rode" stated, the site sentence needs a rewrite — it contradicts "all-chain" as written. Which is correct: all-chain, or 10 m chain plus 50 m rope rode?
2. **Kedging** (carried from v2): the site teaches kedging — taking the anchor out to deeper water by dinghy — but SBC boats don't carry a dinghy. The 14 Dec merged master carries the same sentence unchanged. Keep as-is until the team confirms whether to keep, reword (e.g. via another vessel or crew in a tender), or drop it.
3. **6.4 DANGER callout**: the doc lost the live "Never winch alone" callout. Kept from the site; confirm the team didn't intend to remove it.
4. **6.2 chain-counter bullet**: the doc lost this live bullet. Kept from the site; confirm the team didn't intend to remove it.
