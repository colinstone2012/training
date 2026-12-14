# Module 2 rebuild notes — 14 Dec merged master onto m2.html

Markup: `_master-merge/v3/site/module2.txt`, built from the live-site export
(`_master-merge/v3/blocks/module2.txt`) with only the deltas below. apply placed all
9 sections (INTRO + Lessons 2.1–2.8); lesson count unchanged (8); all 8 [[K]] blocks
kept in place (2.1 ×3 media slots, 2.4 gust table, 2.5/2.6/2.7/2.8 media slots).

## (a) Adopted team deltas

- **2.1** Forecast source sentence now reads "…issued at 5 pm the previous evening,
  then, if wanting more detail, check the latest MetService marine forecast." — the
  doc's conditional clause is a genuine nuance (5 pm Signals forecast first, MetService
  only for more detail). Site naming "Check Signals in the SBC app" kept.
- **2.2** Tide-pin sentence gains "…for where you are planning to go." (coherent doc
  addition: tides for the planned destination, not just current position).
- **2.2** New team bullet adopted after Spring/Neap: "»» Look on the SBC app for the
  tides before and during your trip — the difference between the “heights” is the
  tidal flow — larger numbers, e.g. 0.5 m going to 2.4 m, means the water will rise
  1.9 m — learn how to read these." Punctuation repaired from the doc's
  "trip- the … flow- larger … 1.9m - learn" (spacing only; wording untouched).
- **2.3** Step 1 gains "Sheltered bays are marked in the SBC Charts page." (full stop
  added; doc had none).
- **2.5** Checklist item 2 now "Bilges: check for water and test the **switch** at the
  helm; check you can see it discharging overboard." (doc wording; live said "test the
  pump at the helm" — the switch is what sits at the helm, and the discharge check is
  retained). Item 4 gains "side to side". Item 4's quiz counterpart (M2-Q13,
  lock-to-lock steering) remains consistent.
- **2.5** Lockbox step 4 gains "If you have bluetooth on, a bluetooth open option will
  show." (new team feature note; doc's missing comma/article repaired mechanically).
- **2.8** Comms paragraph gains the doc's closing sentence: "The plotter link helps
  SBC locate the boat but isn’t a substitute for a working communications device."

## (b) Flagged conflict paragraphs adopted (team wording wins)

- **#186 (2.5, checklist item 7)** — team: "7. Plotter: correct position, sounder on."
  / 12-10 fix (current live): "…sounder and relevant alarms on." → **team adopted**;
  live's "and relevant alarms on" removed. See (d) — this reverts a live instruction.
- **#208 (2.6, fitting step 3)** — team: "…fasten every strap. SBC recommend NOT using
  inflatable jackets for Children." / 12-10 fix: "…fasten every strap, we do not advise
  inflatable life jackets for children." → **team adopted** (verbatim, including the
  team's capitalisation of "Children"). See (d).
- **#209 (2.6, closing paragraph)** — team: "…They save lives. Wear yours." / 12-10 fix
  drops both sentences. → **team adopted** = live site already carries it; no edit
  needed, live wording retained.

## (c) Residue excluded or repaired

- No "(wrong information)", session notes, "This needs to be re written", or stray
  `[BOX]` reached the module (none present in module-2 doc lines).
- Doc's mechanical garble repaired where adopted: "trip- the"/"flow- larger"/"1.9m -
  learn" → em dashes and unit spacing in the 2.2 bullet; "will show" lockbox sentence
  given its comma and article.
- 2.2 bullet kept the doc's curly quotes around “heights”; unit spacing normalised to
  site style (0.5 m, 2.4 m, 1.9 m).

## Live wording kept over the doc (per rulings — doc lost live content, no flagged conflict)

- **2.1** intro line: live "relying on the weather forecast for land." kept; doc's
  "…a weather forecast for land, they are different." not adopted (trivial add-on,
  provenance unclear).
- **2.4** live "SBC's operating limits are **displayed** in the app … today's
  **applicable limit**" kept; doc's "reflected in the app … today's operating limits"
  is wording drift with no content gain.
- **2.6** intro: doc appends "They save lives." to the first paragraph — excluded as
  duplication of conflict #209's team sentence, which lives in the closing paragraph.
- **2.6** inventory paragraph: live kept in full, including "This is equipment
  inventory, not passenger capacity." and "stowed under the **port** passenger seat" —
  the doc dropped both without a flagged conflict.
- **2.6** fitting step 2: live kept — "Check the inflatable's **cylinder is seated and
  screwed home**, the indicator (if fitted) is green, …". The doc's shorter step
  ("Check the inflatable's cylinder indicator is green…") loses the seated/screwed-home
  safety detail with no flagged conflict → live wins (as directed).
- **2.8** live paragraphs "File your Trip Report with Coastguard before departure…"
  and "Close the report within 30 minutes of returning…" kept — the doc dropped both
  entirely, along with the 15:20 knowledge check. None are flagged conflicts → live
  kept, including the "You're back at 15:20 → close by 15:50" check. Quiz item
  M2-Q29 (30-minute closure) remains valid.
- **2.8** comms paragraph: live "The VHF and a charged, waterproofed phone … are the
  usual combination." and "your **third** layer" kept; the doc's variant ("We supply
  the VHF and require members to carry a charged, waterproofed phone … are the usual
  combination." — garbled grammar) and "your safety layer" were not adopted.

## Quiz bank audit (29 items, ids/count unchanged, JSON valid)

- M2-Q23 "why" edited minimally: "keep the depth alarm on, and" → removed, because the
  adopted team wording for checklist item 7 (#186) no longer instructs alarms on.
  Now: "Anchor deeper to compensate, and remember the 10 m anchoring cap."
- All other items checked against the adopted text (lifejacket counts/fit, 6-person
  capacity, fog, gust bands, Maritime Radio times, spring tides, Trip Report filing/
  closure, two independent means) — no further facts changed. M2-Q03's "under the port
  passenger seat" still matches the retained live wording.
- The 15:20/15:50 closure check lives in the lesson body (kept) and is backed by
  M2-Q29 in the bank.

## (d) Open questions for Colin

1. **Checklist item 7 (conflict #186)**: adopting the team wording reverts the live
   instruction "sounder and relevant alarms on" to plain "sounder on". If the 12-10
   alarms wording was a deliberate safety fix, team wording here loses it — please
   confirm "sounder on." is intended.
2. **Bilges item 2**: doc says "test the **switch** at the helm" vs live "test the
   **pump** at the helm". Adopted the doc; confirm which is the intended instruction
   (or whether it should read "test the pump **via the switch** at the helm").
3. **"SBC recommend NOT using inflatable jackets for Children." (#208)**: adopted
   verbatim; mid-sentence capital "Children" is as written in the team wording —
   happy to lowercase if that wasn't intentional.
4. **Lockbox bluetooth sentence**: doc's "If you have bluetooth on a bluetooth open
   option will show." was adopted with only punctuation repaired. Please confirm the
   intended phrasing (and capitalisation of "Bluetooth").
5. **2.2 doc first line** also says "In **the Charts page** in the SBC app" vs site's
   "In Charts in the SBC app"; the adopted 2.3 addition says "SBC Charts page". Site
   naming kept in 2.2 — confirm which app-page naming the club prefers.
6. **2.6 inventory paragraph**: doc drops "This is equipment inventory, not passenger
   capacity." and the word "port" — assumed merge loss; live kept. Confirm.
7. **2.8**: doc dropped the "File your Trip Report…" and "Close the report within 30
   minutes…" paragraphs and the 15:20 check; also garbled the comms sentence and
   renamed "third layer" to "safety layer". Live kept throughout; the doc's new
   plotter-limitation sentence was adopted. Confirm the drops were unintentional.
