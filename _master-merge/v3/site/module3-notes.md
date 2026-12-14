# Module 3 (m3.html) — merge notes, 14 Dec master

Applied with `site_apply.py apply`; 8 sections (INTRO + 7 lessons), lesson count unchanged (7). All [[K]] blocks placed verbatim, no drops.

## (a) Adopted team deltas (clean edits)
- **L3.4 new EPIRB paragraph** (new doc sentence, coherent): "This transmits your precise GPS coordinate location to the search and rescue centre in Wellington which then gets relayed to all emergency services." — capitalisation repaired ("GPS Coordinate" → "GPS coordinate"), placed after the abandon-ship paragraph.
- **L3.7 new Operations-line paragraphs**: adopted the two clean doc sentences "SBC run an operations line available when boats are on the water. If not an emergency, call the Operations team first." and "If there is imminent danger or life at risk, follow the below:" (comma added) before the chevron list. Live opener ("Coastguard membership…"), bullets and closing sentence kept.

## (b) Flagged conflicts adopted (team wording wins)
- **#273 (L3.4 EPIRB activation)** — Doc/team: "It alerts rescue services via satellites and provides identifying information and, on GPS-equipped units, a position. This will be the thing that saves your life" (final period added). Live (12-10 fix): "It alerts the Rescue Coordination Centre New Zealand via satellite… It keeps transmitting for days." Adopted team; dropped live clause "It keeps transmitting for days."
- **#275 (L3.4 "Tell rescuers if you activate it…")** — Doc/team standalone paragraph: "Tell rescuers if you activate it, and keep it transmitting until directed otherwise. Lesson 8.12 covers abandoning ship." Live already carries that exact sentence inside the abandon-ship paragraph (which ends "…covers abandoning ship in full."). Team wording therefore already present; the duplicate standalone doc paragraph was NOT added (it would duplicate the sentence and the 8.12 link). No wording change.
- **#262 (L3.2 lat/long reading)** — Doc/team: "…twenty-four (decimal) point two one five minutes south; … forty-six (decimal) point eight zero zero minutes east." Live: "…twenty-four point two one five minutes…". Adopted team; repaired "(decimal)point" → "(decimal) point" spacing.
- **#284 (L3.5 flares bullet)** — Doc/team: "»» Two orange smoke floats and two red handheld rocket flares." Live: "…two red handheld flares." Adopted team ("rocket").
- **#287 (L3.5 handbook bullet)** — Doc/team: "»» VHF handbook." Live: "»» Skipper's checklist, VHF Users Handbook and Collision Regulations handbook." Adopted team wording per ruling; the live bullet carried real contents (checklist, Users Handbook, Collision Regulations) — see open questions.
- **#289 (L3.5 flare handling)** — Doc/team: "(Keep burning flares away from people, fuel and canopies. Hold as directed by the manufacturer, away from the body and over the downwind side where hot material can fall safely). (wrong information) Deploy smoke floats in the water downwind as directed." Live: same text without parentheses/rounding-off styling. Adopted team wording with the "(wrong information)" marker deleted.
- **#299 (L3.7 title)** — Doc/team "You on-water assistance network" vs 12-10 "On water assistance". NOT applied: lesson titles never change; live title "Coastguard: your assistance network" kept.

## (c) Residue excluded / repaired
- "(wrong information)" in L3.5 — deleted; flare-handling text kept (see #289).
- "Report anything used or in the app…" (L3.5) — truncated doc; restored live clause: "Check expiry dates and report anything used or expired in the app so it's replaced before the next trip." (doc also lost the "Check expiry dates and" prefix).
- `[BOX] **CHECK »**` (L3.1) — export artifact; rendered as live `[CALLOUT |» CHECK]` callout. Doc's `**KNOWLEDGE CHECK »**` bold prefixes rendered as plain `KNOWLEDGE CHECK »` boxes.
- L3.4 doc duplication: "Tell rescuers…" appeared twice in the merged doc (once merged into the long paragraph, once as #275); duplicate not carried.
- L3.7 doc bullets had "meeting point.." (double period) — live single period kept.
- L3.6 doc variant "Dry powder is designed for fuel and/or electrical fires" — NOT adopted (not flagged, and live "Dry powder suits fuel and electrical fires" is the reviewed baseline; unclear which side authored the change — see open questions). Live link to Lesson 8.9 kept (doc lost it).

## (d) Open questions for Colin
1. **L3.5 handbook bullet**: adopting team #287 ("»» VHF handbook.") deletes the live references to the Skipper's checklist and the Collision Regulations handbook. Team wording wins per your ruling, but please confirm the checklist/Collision Regulations shouldn't be re-listed elsewhere.
2. **L3.6 extinguisher wording**: doc says "Dry powder is designed for fuel and/or electrical fires…"; live says "Dry powder suits fuel and electrical fires…". Kept live — genuine edit or merge noise?
3. **L3.7 garbled intro paragraphs**: the doc had two unusable drafts — "If possible and no immediate danger call SBC operations first we are here to help and run an operations team on call for any issues." and "In emergencies and if the Operations team is not available for any reason can use the following" — not repaired (no invention). Their intent appears covered by the two clean sentences adopted; confirm no additional instruction was intended.
4. **L3.7 internal tension (from the doc itself, adopted as-is)**: "If not an emergency, call the Operations team first" sits alongside the live/12-10 bullet "Non-urgent assistance, such as breakdown or tow: *500 or 0800 BOATIE" and the knowledge check answer "Coastguard on *500 or 0800 BOATIE. Let SBC know." — which is authoritative for a non-urgent tow?
5. **EPIRB "keeps transmitting for days"**: the team wording (#273) dropped the live duration fact; the lesson now says "keep it transmitting until directed otherwise". Quiz bank updated accordingly — confirm "for days" is no longer claimed.

## Quiz bank (36 q) — edits made
- M6-Q21: option → "2 x orange smoke floats and 2 x red handheld rocket flares"; why aligned (#284).
- M6-Q17: option/why "keeps transmitting … for days" → "…until directed otherwise" (matches #273 + #275 adopted wording).
- M6-Q16: why "…to the Rescue Coordination Centre NZ via satellite" → "…to rescue services via satellite" (matches #273; the Wellington SAR centre is covered by the adopted GPS paragraph).
- All others audited against adopted text (Mayday script, Ch 16, DSC, Pan-Pan, grab bag, smoke float downwind, expiry reporting, *500/0800 BOATIE, first aid restock) — consistent; ids, count (36), and JSON validity unchanged.
