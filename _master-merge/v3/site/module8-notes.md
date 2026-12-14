# Module 8 — Emergencies · merge audit (14 Dec master → site)

Applied with `site_apply.py apply` (14 sections: INTRO + 13 lessons). Lesson count unchanged (13). Quiz bank untouched in size/ids (36 questions, M7-Q01–M7-Q36); JSON validated.

## (a) Adopted team deltas
- **8.3 Engine failure — tow call ordering.** Live: "then call Coastguard on \*500 to arrange a tow and inform SBC shore base (after hours: 09 475 6444)" → adopted: "If she won't run, assess the danger level, then **first call SBC Operations shore base (after hours: 09 475 6444)**. Use Mayday on Channel 16 only if…" (flagged conflict; team wording wins — see (b)).
- **Quiz M7-Q12** ("The engine is dead, you are anchored safely, no danger. Who do you contact for a tow?") aligned to the adopted fact: correct option now "SBC Operations shore base first (after hours: 09 475 6444)"; `why` rewritten to match ("call SBC Operations shore base first … they will arrange assistance. Mayday is for grave and imminent danger only."). Stem, other options, id, answer index and count unchanged.
- No other wording deltas exist between the 14 Dec master and the live site for this module (verified by full diff of the merged file against the exported blocks). Every other lesson (8.1, 8.4–8.13) is word-for-word the live text.

## (b) Flagged conflict paragraphs adopted
- **Tow call ordering (Lesson 8.3, final paragraph).**
  - Team / merged master (adopted): "If she won't run, assess the danger level, then first call SBC Operations shore base (after hours: 09 475 6444). Use Mayday on Channel 16 only if you're drifting into grave and imminent danger, or Pan-Pan if it's urgent."
  - Live site (superseded): "If she won't run, assess the danger level, then call Coastguard on *500 to arrange a tow and inform SBC shore base (after hours: 09 475 6444). Use Mayday…"
  - Rulings §1 names this exact M8 example ("M8 tow call becomes 'first call SBC Operations shore base…'"). Note: the paragraph does not appear in MERGE-CONFLICT-REPORT-2026-12-14.md's list of 30 — adoption rests on RULINGS §1. Flagged below as an open question only in the sense of report completeness; the wording itself is decided.
- No other flagged-conflict paragraphs belong to Module 8 (the report's 30 map to M0–M3, M6, M9 topics: trim #65, EPIRB #273/#275, flares #284–#289, litres #908, etc.).

## (c) Residue excluded / mechanical damage repaired (by keeping live text)
All of these appear only in the merged doc; the live (reviewed) text was kept, which is the repair:
- 8.2 ladder bullets: doc lists them out of order (DSC, EPIRB, 111, then Routine, PAN-PAN, MAYDAY) and carries merge damage `**»» DS**C**:` and `**»» Routine assistance(no urgency):**` (missing space). Live order kept: Routine assistance (no urgency) → PAN-PAN → MAYDAY → **DSC** → **EPIRB** → **111**. **Nothing dropped** — the doc contains all six bullets, only reordered/damaged; no flagged conflict replaces any of them, so the fix-list-restored live ladder stands intact (DSC/EPIRB/111 verified present in m8.html).
- 8.3: "orsafely positioned" → live "or safely positioned".
- 8.5: "If youdotow:" → live "If you do tow:".
- 8.6 media slot: doc appends "· Drive file: M7-02 staged MOB drill.mp4" — export artifact, not content; live slot kept.
- Lost inline links in the doc ("(Lesson 8.12)", "(Lesson 5.11)", "(Lesson 2.8)", "Refer to Lesson 9.2", plain ↩ refresher lines): live markdown links kept (formatting is not wording).
- Doc's `**KNOWLEDGE CHECK »**` bold-tag styling normalised to the site's `KNOWLEDGE CHECK » ` box form.
- No "(wrong information)", session notes, "[COLIN:", "[VERIFY" or `**` residue reaches m8.html (checked: 0 occurrences of `**`, `[[`, `[COLIN:`, `[VERIFY`).

## (d) Open questions for Colin
1. **8.2 ladder bullet order.** The doc lists DSC → EPIRB → 111 before Routine assistance/PAN-PAN/MAYDAY; the site's ladder narrative says "Pan-Pan → Mayday → DSC → EPIRB → 111" and lists them in that order. Kept the live order. Is the doc's reordering intentional (e.g. prioritising the digital/automatic alerts), or merge shuffling?
2. **8.3 tow-call conflict not in the 14 Dec report.** The report's 30 paragraphs do not include this one, yet RULINGS §1 cites it as a team-wins example. Confirm the adoption (done here) and, if it should be tracked, add it to the report.
3. **Quiz M7-Q12 rewrites.** With "call SBC Operations shore base first" adopted, the *500/Coastguard tow path no longer appears in the 8.3 lesson text at all (8.4 still covers "\*500 or 0800 BOATIE" for non-urgent help). Confirm members should no longer be taught to call Coastguard \*500 directly for a tow after engine failure.
