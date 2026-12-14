# Module 1 merge audit — 14 Dec merged master → m1.html

Markup: `_master-merge/v3/site/module1.txt` · applied with `v2/site_apply.py apply` (8 sections, all [[K]] blocks placed verbatim: K1/K2 in 1.1–1.2, K1 elsewhere).

## (a) Adopted team deltas
- **1.2 engine intro** — "Yamaha 115 hp petrol **4 stroke** outboard" (was "petrol outboard").
- **1.2 start-up steps** — new first step "Turn the batteries on"; doc's broken numbering (empty "1.", then 1/1/3/4/4) renumbered sequentially 1–5.
- **1.2 trim paragraph** — replaced the 12-10 trim paragraph with team-protected paragraph #65 (see (b)); team wording wins, so the "two trim switches: one on the throttle and a backup on the engine" sentence is gone, replaced by "The Engine has a trim switch on it if the helm switch ever fails."
- **1.5 sounders** — new team sentence adopted: "Some of our boats are equipped with external (separate to the plotter) sounders for depth and fish finding." Placed after the plotter power-on paragraph, before "At induction you'll learn to:".
- **Quiz M1-Q06 why** — kill cord fact changed (12-10's "small button below the key hole" no longer in the adopted step): why now reads "It clips to the kill switch at the ignition and the boat key…" and drops the trailing "Keep it connected whenever the engine is running." (that sentence is the 12-10 wording Colin excluded for M0.2, conflict #30). Same id, options, answer, count (31).

## (b) Flagged conflict paragraphs adopted (team wording wins)
- **#59 (1.2 intro)** — team: "Yamaha 115 hp petrol 4 stroke outboard" · 12-10 fix: "Yamaha 115 hp petrol outboard". Adopted team.
- **#61 (1.2 step)** — team: "Attach the kill cord at the ignition. If it isn't connected properly, the engine alarm will sound and it will fail to start." · 12-10 fix: "Attach the kill cord to the kill switch, the small button below the key hole… This is a common mistake early in the morning." Adopted team (the "common mistake" sentence is dropped; double space in "engine  alarm" repaired).
- **#64 (1.2 step)** — team: "If it is missing **or not a steady stream**, stop the engine and contact SBC." · 12-10 fix: "If it is missing, stop the engine…". Adopted team.
- **#65 (1.2 trim)** — team-protected would-delete paragraph: "Trim controls the angle of the engine. Trim down for low-speed handling and getting onto the plane… The Engine has a trim switch on it if the helm switch ever fails." · 12-10 duplicate in the merge: "Trim controls the angle of the engine up and down. Trim right down when leaving the berth…; this gives you maximum steering and an easy take-off… There are two trim switches…". **Kept #65, dropped the 12-10 duplicate.** The site's trim paragraph therefore changes wording.
- **#81 (1.3 induction paragraph)** — team: "At the induction we'll show you the priming bulb near the fuel filter and emergency fuel shut-off. Only troubleshoot…" · 12-10 fix (current live text): "…the priming bulb near the fuel filter (squeeze it until firm if the engine runs rough after idling) and the emergency fuel shut-off, including how to close it…". Adopted team — the parenthetical and "including how to close it" are dropped. See open question 3.
- **#92 (1.4 knowledge check)** — both sides agree on the check text; team version carried the editorial note "This needs to be re written". Note deleted, check kept (live text was already clean).

## (c) Residue excluded or repaired
- "1." empty step line (1.2): dropped; steps renumbered 1–5.
- "(centered)" → "(centred)" in 1.2 step 3.
- "engine  alarm" double space → single (1.2 step 2).
- 1.5 stray " . ." after the new sounders sentence → single full stop.
- "**»»Fire buckets and bailer:**" (doc 1.6) — live site already has the correct "»» **Fire buckets and bailer:**"; kept live, no damage reached the site.
- "everyday  knot" (doc 1.7) — live site already reads "everyday dock knot"; kept live.
- Doc-stripped links kept from live: [Lesson 9.2](m9.html#m9-9-2) (1.3), [Module 2](m2.html) (1.5), [Module 3](m3.html)/[Lesson 2.6](m2.html#m2-2-6) (1.6), [Lesson 6.1](m6.html#m6-6-1) (1.7).
- No `**`, `[[`, `[COLIN:`, `[VERIFY` residue left in m1.html (checked).

## (d) Open questions for Colin
1. **1.2 tilt paragraph** — doc reads "Tilt the engine fully up once berthed, or partially up when beaching and in shallow water"; the reviewed live text says "Tilt the engine fully up for berthing, beaching and shallow water". Unflagged, so live wording kept (fully up for beaching). Confirm which is intended — it changes the beaching procedure.
2. **1.2 knowledge check** — "Put the start-up steps in order. (Kill cord, engine down, neutral, key ON, check display, start, check tell-tale.)" now sits under a 5-step list that begins "Turn the batteries on". Doc left the check unchanged, so I did too — should the answer list gain "batteries on" at the front?
3. **1.3 induction paragraph (#81)** — adopting the team wording removed the live operational detail "(squeeze it until firm if the engine runs rough after idling)" and "including how to close it". Confirm the trim is intended and that "emergency fuel shut-off" should stay named at all (the reviewed baseline was said to avoid claiming it, yet still carried the sentence).
4. **1.1 bilge pump sentence** — doc has "removes any water… and we'll show you where and how to check it at induction" (and drops the live scuppers sentence); live wording kept. Confirm the scuppers sentence should stay and whether "how to check it" was meant to be added.
5. **1.4 parallel switch** — doc: "sits between them… If the start battery is flat and engine struggles to start, the parrellel links…" (typo); live: "sits beside them… If the start battery is flat, it links…" plus "(the engine's generator, typically around 14.3 V)". Live kept; confirm "beside" vs "between".
6. **1.7 fender paragraphs** — doc: "when alongside anything" / "Set the fender at dock level"; live: "when alongside." / "Set the fattest part at dock level". Live kept.
7. **#65 wording quirk** — "The Engine has a trim switch on it…" (capital E mid-sentence) adopted verbatim as team-protected; flag for a later copy-edit if wanted.
8. **Doc-only anchors** — "CLUB MEDIA SLOT · … · Drive file: …" lines and lesson durations in the doc are position/heading anchors only; existing site media slots K1–K2 were reused per lesson, no new slots invented.
