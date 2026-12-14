# Module 5 — Rules of the water · audit notes (v3 rebuild, 14 Dec merged master)

Baseline: live m5.html (11 lessons, kept). Merged master: /tmp/merged-mods/module5.txt.
Markup: _master-merge/v3/site/module5.txt · apply reported `applied 12 sections`.

## (a) Adopted team deltas (clean edits)
- None beyond the flagged conflict paragraphs — the merged master's module 5 body text is otherwise
  identical to the live site (lesson-for-lesson, paragraph-for-paragraph). All diagram/media/table
  positions match the live site's blocks.

## (b) Flagged conflict paragraphs adopted (team wording wins)

**#404 — 5.1 lookout sentence** (changed-both-sides)
- Team (adopted): "Ask your crew to help, but remember that responsibility remains with you, the Skipper."
- 12-10 fix / live site: "…remember that responsibility (falls on the skipper) remains with you."
- Residue repair: the team sentence in the master ends "…the Skipper, your responsible." — a trailing
  garbled fragment. Dropped the fragment, kept the coherent team wording; nothing invented.

**#405 — 5.1 speed sentence** (changed-both-sides)
- Team (adopted): "…Always drive to the conditions and if in doubt call the Operations team."
- 12-10 fix / live site: "…when approaching unfamiliar water. (drive to the conditions)"
- Residue repair: removed the stray closing ")" after "Operations team" (mechanical merge damage).

**#420 — 5.2 Waitematā 12-knot zone** (a-silently-edited)
- Team (adopted): "In the marked Waitematā 12-knot zone between Westhaven and Bayswater, the local
  12-knot limit applies. The closer-distance 5-knot restrictions still apply. Check signs and current
  Harbourmaster guidance."
- 12-10 fix / live site: "…the local 12-knot limit applies where permitted. The 5-knot rules above still
  apply inside it: within 200 m of the shore and within 50 m of any other boat or person. Check signs and
  current Harbourmaster guidance."
- This is a flagged conflict, so team wording wins per RULINGS.md. Note: the live version spelled out the
  200 m / 50 m distances; the team version folds them into "the closer-distance 5-knot restrictions".
  The safety detail survives in the kept site block [[K3]] (the zones figure caption text says "the
  5-knot rules above still apply inside it: within 200 m of the shore and 50 m of any other boat or
  person"), so no reader loses the numbers — see open question 1.

## (c) Residue excluded / repaired
- #404 trailing "your responsible" — dropped (garbled fragment; live clause not restored because the
  flagged team wording supersedes it).
- #405 stray ")" — removed.
- No session-note (`>>`) sentences, "(wrong information)" markers, or "This needs to be re written"
  residue appear in the module 5 master text. No `[BOX]` or other export artefacts present.
- Formatting restored / kept per live site (formatting is not wording): bold intro line; the
  `[Lesson 5.8](#m5-5-8)` inline link in 5.7 (doc had lost it to plain text); bold `**…:**` lead-ins on
  the 5.4 day-shape and 5.10/5.11 chevron bullets; the `KNOWLEDGE CHECK »` box prefix.

## Diagram / media / table blocks — placement
All blocks placed; **none dropped**. Doc DIAGRAM / CLUB MEDIA SLOT lines map onto existing site blocks:
- 5.2: D5.5.2-1 five-knot.png → [[K1]]; D5.5.2-2…5 (waitemata-12, westhaven-5, hmb-5, gh-5) → the four
  figures inside the single site block [[K3]] (zones grid). [[K2]] `<hr>` kept between them as live.
- 5.3: D5.5.3-1 (site drawing) → [[K1]] "READING LIGHTS AT DUSK" SVG.
- 5.4: D5.5.4-1 row-zones → [[K1]]; -2 row-crossing-right → [[K2]]; -3 row-crossing-left → [[K3]];
  -4 row-headon → [[K4]]; -5 row-overtaking → [[K5]]. [[K6]] give-way table and [[K7]]/[[K8]] day-shape
  markbar+markgrid kept at live positions (doc carries no DIAGRAM lines for them; text refers to them).
- 5.7: D5.5.7-1…16 (01-soundings … 16-seabed-type) → the single site tilegrid [[K1]], which contains all
  16 chart-symbol cards. No new slots invented.
- 5.8: D5.5.8-1 (site drawing) → [[K2]] "COMING IN FROM THE SEA" SVG (kept after the lateral-marks
  numbered item, as live); [[K1]] six mark cards kept above it; D5.5.8-2 cardinal-clock → [[K5]];
  [[K6]] clock-face-trick box kept; D5.5.8-3…5 (10-shipping-channel, 11-cardinal-mark,
  14-light-sectors) → [[K7]] tilegrid. [[K3]] edge table and [[K4]] buoy table kept (doc lost both table
  lines; adopted text does not contradict them).
- 5.9: D5.5.9-1…5 (15-anchorage, 09-fishing-prohibited, 12-isolated-danger, 08-rock, 16-seabed-type) →
  [[K1]] tilegrid; the three CLUB MEDIA SLOT VIDEO lines → [[K2]]/[[K3]]/[[K4]] (M3-09 Westhaven,
  M3-10 Half Moon Bay, M3-11 Gulf Harbour).
- 5.10: D5.5.10-1…6 (17-flag-a-diver-down … 22-flags-n-over-c-distress) → the single [[K1]] flags
  tilegrid (the doc interleaves a DIAGRAM after each bullet; the site keeps all six flags in one grid).
- 5.11: D5.5.11-1 (site drawing) → [[K1]] "SOUND SIGNALS" SVG.

## Quiz audit
BANK extracted and json.loads-ed: 50 questions, 50 unique ids, every question has stem/options/answer/why
with a valid answer index; count and ids unchanged — no edits needed.
Every module-5 fact checked against the adopted text: 5-knot distances (50 m / 200 m), dive-flag 200 m,
hanging-over-the-side rule, 500 m ahead / 200 m tanker sides, exclusion zone, never tie to marks, red-can
port / green-cone starboard (in and out), cardinal flash patterns (constant N, 3 E, 6+long S, 9 W),
isolated danger, safe water, special marks, ski lanes (orange/black, right-hand side), head-on both turn
right, red-sidelight give-way, all-round white light caution, steady bearing, rivers keep-right,
sounding + tide arithmetic (M2-Q33), Chart 532 backup, cable zones — all still match the adopted text.
The two merged-master fact changes elsewhere in the doc set (tow call ordering, fuel litres) are M8/M9
content and do not appear in this bank. No question turns on the Waitematā 12-knot zone wording.

## (d) Open questions for Colin
1. **Waitematā 12-knot zone (#420).** Team wording adopted, but the live/12-10 version spelled out the
   safety distances ("within 200 m of the shore and within 50 m of any other boat or person") where the
   team version says only "the closer-distance 5-knot restrictions still apply". The detail still shows
   in the zones figure block. If Colin prefers the explicit distances in the paragraph, restore:
   "…applies where permitted. The 5-knot rules above still apply inside it: within 200 m of the shore and
   within 50 m of any other boat or person."
2. **15 m vs 20 m (5.6, COLREG rule 9(b)).** The site text says "boats under 15 m … always move first";
   COLREG rule 9(b) uses 20 m. This was already carried as an unresolved check in the v2 pass
   (_master-merge/v2/fixed/module5.txt comment) and the 14 Dec merged master does not resolve it
   (doc says 15 m, same as live). Kept live wording; figure still needs verification before publishing.
3. **"Two cones points together" (5.4 day-shape bullet).** Typo present identically in live site and
   merged master ("points" for "point"). Not a team edit, so left as-is — flag for a future wording pass.
4. **Doc-only DIAGRAM lines with no matching site block:** none. Every doc diagram line maps to an
   existing site block (16 chart-symbol cards → one tilegrid; 6 flags → one tilegrid; 4 speed-zone
   figures → one zones block), so nothing needed dropping and no new slots were invented.
