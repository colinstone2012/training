# CHANGES.md - Restructure v2 log

Branch: `restructure-v2`. Built from the Restructure & Copy Brief (7 Dec 2026).
One commit per phase. Quizzes ride along inside their module files and are rebuilt AFTER the course structure is final (owner decision, 7 Dec 2026) - displaced quiz questions are still listed here per brief rule 1.

## Phase 1 - File renames, nav, placeholders

### Renames (old file -> new file, content unchanged for now)
- `m3.html` (old Module 3, Rules of the water) -> `m5.html`
- `m5.html` (old Module 5, Anchoring) -> `m6.html`
- `m6.html` (old Module 6, Safety kit & comms) -> `m3.html`
- `m7.html` (old Module 7, Emergencies) -> `m8.html`
- `m0`, `m1`, `m2`, `m4` keep their names.

### Redirect decision
Brief section 7 resolves section 2's redirect requirement: every old URL (`m0.html`-`m7.html`) still exists after the rename - it just serves new content. No redirect stubs are needed; a small "Course updated" notice on the home page is the agreed mitigation (added in the clean-up phase).

### Footer nav re-pointed to the new order
- new `m3.html` (old M6): Previous m2, Next m4 (was m5/m7)
- new `m5.html` (old M3): Previous m4, Next m6 (was m2/m4)
- new `m6.html` (old M5): Previous m5, Next m7 (was m4/m6 - the old next pointed at itself after the rename)
- new `m8.html` (old M7): Previous m7, Next m9 (was m6/back-to-course)

### Placeholder stubs created (replaced by real pages in phase 3)
- `m7.html` - Module 7, Out on the Gulf
- `m9.html` - Module 9, Coming home & handover
- `glossary.html` - Glossary
- `finish.html` - Course complete

### Notes for later phases
- Stray `<p>#</p>` spotted in `m0.html` (line ~101) in addition to the old M5/M7 ones the brief lists - add to the clean-up list.

## Phase 2 (part 1) - M0 rebuild + glossary

- M0 title unified: "Welcome & key terms" (title tag, header h1, module h1, strap).
- Strap-line set to "WELCOME ABOARD" per brief section 6.5.
- Removed the duplicate in-main H1 + eyebrow (duplicate-title fix).
- Removed the duplicate M0-01 media slot (kept the top one).
- Lesson 0.2 rebuilt as "Twelve terms that matter" - the brief's 12 must-know terms (kill cord drafted new, consistent with M1/M4 wording).
- Lesson 0.3 deleted; all 34 terms moved to `glossary.html` (alphabetical), including the two near-duplicate plotter/chart entries kept verbatim.
- Knowledge checks moved with their terms: cleat + knots checks stay in 0.2; scuppers + underway checks moved to the glossary "Test yourself" block (their terms are glossary-only now).
- "How this course works" block added with `data-audience="club"` (induction-not-qualification line).
- Meta line: "Module 0 of 9 - about 15 minutes" (6 + 8 lesson mins).
- MOB glossary entry cross-reference updated Module 7 -> Module 8 (new order).
- Stray `<p>#</p>` in m0 removed (in addition to the brief's old-M5/old-M7 list).
- TOC nav updated in all module pages to the new 10-module chain + glossary.

## Phase 2 (part 2) - M2 rebuilt to the real timeline; old M6 trimmed

New M2 lesson order (brief 4.3): 2.1 Weather / 2.2 Tides / 2.3 Trip plan (five lines) / 2.4 Go-no-go decision (NEW) / 2.5 Check-in & pre-departure / 2.6 Lifejackets (merged) / 2.7 Skipper's briefing / 2.8 Trip report & close the loop.

- Weather (2.1): go/no-go habit para, operating-bands table, management para and the 28 kn check MOVED to new 2.4. 12 kn check stays with weather.
- Go/no-go (2.4): new lesson built from the moved pieces + a five-factor checklist (weather, tide, fuel link to M1.3, crew, skipper fatigue).
- Trip plan (2.3): the five-line plan from old 2.6; checks and report content moved to 2.8.
- Lifejackets (2.6): old 2.1 merged with old 6.1 - the serviceability bullet, the findable-by-search-pattern sentence and the 28 kg child-jacket check came from old 6.1; the duplicate inventory/child/own-jacket bullets were NOT duplicated (old 2.1 already covered them). Old 6.1's "M2-01 refresher" slot dropped (same video as the merged lesson's M2-01 slot).
- Trip report (2.8): old 2.6 report paras + old 6.3's two-independent-means content merged into one para (plotter third-layer clause kept); three checks: close-within-30, VHF-fails fallbacks, phone-dead (from old 6.3).
- Check-in (2.5): the "Appendix A" reference replaced with an inline app check-in club block (no appendix exists) - data-audience="club".
- Cross-ref fix: briefing's "(Lesson 2.1)" lifejacket reference -> "(Lesson 2.6)".
- Meta line: "Module 2 of 9 - about 62 minutes".
- Old M6 (now m3.html): lessons 6.1 and 6.3 DELETED (merged into M2); stray "<p>#</p>" removed. Remaining old-M6 sections: 6.2 VHF, 6.4 EPIRB, 6.5 flares, 6.6 fire/extinguisher, 6.7 Coastguard.
- Quiz displacement (logged, not edited - quizzes rebuilt after the course build): the old M6 bank (36 q) will contain trip-report/two-independent-ways questions whose content now lives in M2.8; M2's bank (29 q) may contain go/no-go questions whose gust-band table moved from 2.4 to 2.4 (same module, new lesson) - no displacement within M2.

### Open [VERIFY] items (colin to check before go-live; remove the inline <code>[VERIFY: url]</code> markers after checking)
1. m2.html 2.6 - "since 9 October 2026, New Zealand requires exactly this standard on recreational craft of 6 m or less" (needs the NZ rule source URL).
2. m2.html 2.8 - "regional bylaws require" two independent means of communication (needs the Auckland navigation bylaw source).
Full-course legal-claim sweep happens in the clean-up phase.

### Wording provenance
- M0's kill-cord entry (the one new term in the twelve) reuses M4's established sentence ("clipped to you whenever the engine runs; it stops the engine if you leave the helm - the cheapest life-saving device on the boat") per the no-invented-facts rule.
- Glossary integrity verified: 34 terms, all unique, alphabetical, both plotter/chart-plotter entries kept verbatim, 2 self-checks.

## Phase 2 (part 3) - M3 rebuilt (old M6 slimmed + old M3 gains), old 3.9 split

- New M3 = old M6 content, retitled "Module 3 - Safety kit & communications", strap "HELP IS A CALL AWAY", meta "Module 3 of 9 - about 44 minutes", quiz header M6->M3.
- Lesson numbering: 6.2->3.1 VHF, 6.4->3.2 EPIRB, 6.5->3.3 Flares, 6.6->3.4 Fire extinguisher & first aid kit, 6.7->3.5 Coastguard.
- Phonetic alphabet (para + spelling SVG + the Spell-ZME check) moved from old 3.9 into 3.1; the VHF lesson's "home ground - Module 3" forward reference now reads "spelled letter by letter below".
- Distress signals para ("Signals you might see - or use") moved from old 3.9 into 3.3 Flares.
- Fire lesson 3.4 keeps locations/types only (extinguisher + first aid kit); the full 5-step engine-fire sequence, the "if the fire won't die" para and the smoke-from-cowling check are PARKED for the M8 Fire & fuel rebuild (/tmp/sbc/m8-fire-sequence.html) - logged so nothing is lost. Mins 8->5.
- 3.5 Coastguard keeps the full contact list (emergency/non-urgent/medical/trip reports); the being-towed PROCEDURE merges into M8 from old 7.10 in phase 3, with a refresher link back here.
- Old 3.9 (m5.html) renamed "Flags & sound signals" (8->6 min); phonetic + distress content moved out; divers-flag and red-flag paras, their SVGs, horn signals and the red-flag check remain.
- Quiz displacement logged (not edited): old M6 bank's phonetic/spelling questions now test content in M3.1 (same module file, so the bank rode along - no cross-module displacement). Old M3 bank may contain phonetic/distress questions - those now test M3.1/3.3 content from m5.html: LISTED for the quiz rebuild.

## Phase 2 (part 4) - M4 reordered; old 4.10 parked for M7

- New order per brief 4.5: 4.1 Controls & helm / 4.2 Low-speed control / 4.3 Hold station & pivot (old 4.5) / 4.4 Marina discipline (unchanged) / 4.5 Departing the berth (old 4.3) / 4.6 Open-water handling & trim (old 4.8) / 4.7 Rough-water discipline (old 4.9) / 4.8 Pontoons & wharves (old 4.7) / 4.9 Berthing: arriving (old 4.6).
- Old 4.1 was already the short refresher the brief asks for (three habits + club underway rules) - kept as-is.
- Old 4.10 (Fishing & onboard activities) REMOVED from M4 and parked (/tmp/sbc/m7-old-4-10.html) for the M7 split (fishing lesson + towing-people lesson). Logged as removed-from-here, merged-into-M7 in phase 3.
- Rough-water 4.7 gained the refresher link back to Module 2.1 (wind against tide).
- Meta: "Module 4 of 9 - about 65 minutes" (4.1 kept its 8-min length; final recalc sweep in clean-up).
- The one in-content cross-reference ("Arrive nearly stopped (Lesson 4.2)") is unchanged by the renumbering.
- Quiz displacement for the rebuild: old 4.10's questions (if any) reference content that moves to M7.

## Phase 2 (part 5) - M6 rebuilt, M1 additions

- M6 (old M5) new order per brief 4.7: 6.1 Knots (minus cleat hitch) / 6.2 Ground tackle / 6.3 Choosing an anchorage (+ caulerpa block under legality) / 6.4 Deploying / 6.5 Retrieving (+ check-and-clean step) / 6.6 Anchoring law, etiquette & moorings (old 5.5+5.6 MERGED) / 6.7 Beaching / 6.8 Overnight. Retitled "Module 6 - Anchoring, beaching & overnight", meta "Module 6 of 9 - about 58 minutes", quiz header M5->M6.
- Cleat hitch moved to M1.7 ("Lines, fenders & cleats", 6->8 min): the moved text reuses the original wording with its cross-reference adapted ("your everyday dock connection here is the bowline, above"). M1.7's "three knots are taught in Module 5" note now points the clove hitch at Module 6.1. Stray "<p>#</p>" in M1.7 removed.
- M6.1 keeps bowline + clove hitch with the M5-06 slot, plants the refresher link back to the cleat hitch in M1.7 (real anchor links, per the refresher-link rule); the moorings para's cleat-hitch reference now points at Module 1.7.
- Caulerpa & biosecurity block added to 6.3 (brief 5.1 content): CAN rules, Hauturu ban to the 40 m contour, check-and-clean zones, bag-and-bin, 0800 80 88 66 report line - [VERIFY: MPI url] marker in place; hard-coded zone lists avoided (links go to MPI at the formatting pass).
- "Check and clean before you move" step added to 6.5 Retrieving with [VERIFY: url].
- Quiz bank answer (brief 4.7): the actual M5/M6 bank holds 32 questions - the quiz SECTION line ("served from 32") was correct; the module header's "30" was wrong. The clean-up phase fixes the header. Logged here so the answer is on record.
- M1.3: visible [VERIFY] note removed from the page (per brief 4.2) - the fuel-dock electrics question is now OPEN ITEM #3 in the VERIFY list.
- M1 quiz line fixed: "10 questions drawn from a bank of 31 - 80% to pass - unlimited re-sits - instant feedback".

### Open [VERIFY] items (running list)
1. m2 2.6 - NZ lifejacket rule (6 m, 9 Oct 2026) source URL.
2. m2 2.8 - regional bylaws, two independent comms source.
3. m1 1.3 - fuel-dock electrics procedure confirmation (club answer).
4. m6 6.3 - MPI caulerpa rules/CAN map URL.
5. m6 6.5 - caulerpa check-and-clean requirement source (same MPI page).

## Phase 2 (part 6) - M5 slimmed and renumbered (completes brief 4.6)

- Old 3.10 (Alcohol, kids & towing) and old 3.11 (Fishing rules & protected places) MOVED OUT of M5 and parked for the M7 build (/tmp/sbc/m7-old-3-10.html, /tmp/sbc/m7-old-3-11.html).
- FACT FIX applied to the parked kids lesson per brief 4.6: the supervisor for drivers under 15 is now "15 or older and within arm's reach of the controls" (was "over 15 - so at least 16"). Both occurrences corrected with [VERIFY: AT harbourmaster guidance] markers. The separate SBC rule ("the person who booked must be 16 or older") is kept as its own club-strictness statement - Colin to confirm whether SBC keeps the stricter 16+ club stance (VERIFY list item 6).
- Old 3.8 (Buoys & marks) SPLIT into: 5.8 "Channel & cardinal marks" (intro, IALA grid, channel-edge marks, cardinal marks + both channel/cardinal checks) and 5.9 "Other marks & transits" (isolated danger, safe water, special, transits, wreck buoy, ski lanes, and the "See them on our own water" video block with the M3-09/10/11 marina-run slots).
- Old 3.7 renamed "The chart: reading the water's map" (marks content now lives in 5.8/5.9).
- Old 3.9 (flags) is now lesson 5.10.
- All remaining lessons renumbered 3.1-3.9 -> 5.1-5.9; module retitled "Module 5 - Rules of the water", meta "Module 5 of 9 - about 71 minutes", quiz header M3->M5.
- M5 now holds: 5.1 Look out & slow down / 5.2 5-knot rule / 5.3 Lights / 5.4 Who goes first / 5.5 Sails, paddles & rivers / 5.6 Big ships / 5.7 The chart / 5.8 Channel & cardinal / 5.9 Other marks & transits / 5.10 Flags & sound signals. Ten lessons, sequential, all slots and checks intact.
- Quiz displacement for the rebuild: old M3's bank may hold kids/alcohol/fishing questions (content now M7) and the bank's lesson references still say 3.x.

## Phase 2 (part 7) - M8 reordered per brief 4.9 (closes the phase-2 move set)

- New order: 8.1 Skipper mindset / 8.2 Calling for help (SPLIT from old 7.9: the Mayday-DSC-111 ladder with a new ladder intro) / 8.3 Engine failure / 8.4 Towing, being towed & reporting (old 7.10) / 8.5 MOB / 8.6 Grounding / 8.7 Medical / 8.8 Fire & fuel / 8.9 Swamping / 8.10 Collision / 8.11 Abandoning ship (old 7.9's remaining half with both abandon-ship checks). Lesson 8.12 "Caught out" (brief 5.6) is NEW CONTENT - built in phase 3 with the other new lessons.
- Phantom "M6-06 refresher" slot in the fire lesson swapped for a text refresher link to M3.4 (extinguisher type & location). Logged as the brief required.
- Refresher links planted: 8.2 -> M3.1 (Pan-Pan/phonetics) + M3.2 (EPIRB); 8.4 -> M3.5 (Coastguard contacts). The full fire sequence was already in old 7.4 - the old-6.6 copy parked in phase 2c was the duplicate and stays out of M3.4.
- Duplicate H1 removed, stray "<p>#</p>" removed (the old-M7 one from the brief's clean-up list).
- Retitled "Module 8 - Emergencies", meta "Module 8 of 9 - about 56 minutes", quiz header M7->M8.
- Note: the old-6.6 fire-sequence park file is confirmed redundant (old 7.4 already held the sequence) - no restore needed.

## Phase 4 - Formatting system

- Component CSS appended to all 12 pages (objectives box, key-takeaways box, four callout types, refresher-link style) - built from the existing palette variables only (navy/gold/surface + the site's existing #B03A2E red for DANGER).
- Objectives box ("By the end of this module you'll be able to...", verbs-first) added to all ten modules; key-takeaways box added before the quiz (before the nextline on m0, which has no quiz).
- All planted refresher links restyled to the .refresher component.
- Callout conversions (wording unchanged): M4.1 club-underway-conditions para -> SBC RULE; M7.3 swimming-off bullet -> DANGER; M7.8 carbon-monoxide bullet -> DANGER; M6.4 "Never winch alone" bullet -> DANGER (promoted out of the deploy list).
- Strap-lines: all ten set (M0 WELCOME ABOARD, M1 KNOW YOUR BOAT, M2 BEFORE YOU GO, M3 HELP IS A CALL AWAY, M4 AT THE HELM, M5 ON THE WATER, M6 ANCHORED, M7 OUT ON THE GULF, M8 WHEN IT GOES SIDEWAYS, M9 HOME AND HOSED).
- Numbered lists for procedures and bullets for factors were already the site convention - verified during the pass, no conversions needed.

## No-text-lost audit (final)

Automated audit: every <p>/<li> block (60+ chars) from main's m0-m7 was checked against the restructured tree (entity-normalised). 414 blocks checked; every unmatched block is one of:
- meta-line and quiz-format rewrites (intentional, logged above);
- the m0 lesson-0.2/0.3 rebuild (intro paras replaced - logged in phase 2a);
- VERIFY-marker insertions and cross-ref fixes (m1 fuel, m2 lifejacket law, m2 briefing ref);
- the logged merges (m2 trip-report + two-independent paras; m6(old) 6.1 fitting li deduped into m2.6's existing version; old 6.3 li merged into 2.8);
- the old-M6 fire-sequence variant - PARKED in /tmp/sbc/m8-fire-sequence.html (old 7.4 already held the sequence; the parked file keeps the alternate wording).
One real defect was caught by the audit and FIXED: lesson 8.11 had lost the 8-step abandon-ship ordered list in the old-7.9 split - restored from main's copy.

## Post-audit repairs (reviewer findings)

- m7 rebuilt cleanly: lessons 7.1-7.4 re-extracted with disjoint per-li parsing (the earlier regex crossed li boundaries), the nested old section removed from 7.4, stale refs fixed ("Lesson 3.2/3.7" -> Module 5.2/5.7; the no-filleting ref -> Lesson 7.3).
- m7 legal-claim sweep: [VERIFY] markers added to the towing observer-age and no-towing-after-dark rules, no-licence-needed, size/measurement, crayfish, reserves, rāhui and selling-catch claims (14 markers on the page).
- m1: wrapped as club content per brief 4.2 - all lessons + intro marked, 1.2 (The engine & drive) left shared as the outboard-basics exception; the fuel-para wrapper repaired to a clean <p>.
- m9.2: the electrics-off bullet now carries [COLIN: confirm fuel-dock electrics SOP] instead of stating the unresolved rule as settled.
- m8 collision lesson reference check: no stale "Lesson 7.9" ref present (the earlier report was from a stale copy); m8.2's Pan-Pan step is named in the ladder intro with the M3.1 refresher.

## Post-audit repairs 2 (reviewer findings)

- m1 lesson 1.2 split per the reviewer: general outboard basics stay shared; eight SF545-specific blocks (Yamaha 115 HP, kill-cord location, display data, two-switch trim layout, bait-board clearance, steering para, both knowledge checks) carry data-audience="club". Block-level wrappers use div (span+block is invalid HTML and silently unwrapped - caught by a live build-switch test). Build switch verified: no-club hides the specific blocks and keeps the shared text.

## Addendum 1: content gaps & assessment (section C deferred per Colin)

### New lessons
- M3.2 "Giving your position" (M3N-01 slot): plotter lat/long read correctly over the radio + the landmark fallback; the VHF lesson's Mayday note links to it; practice prompt included.
- M3.3 "Do I need a radio licence?": certificate required for routine VHF (Trip Reports), anyone may use it in an emergency [VERIFY: Maritime NZ / Coastguard]; club call signs noted.
- M3 old lessons renumbered 3.4 EPIRB, 3.5 Flares, 3.6 Fire, 3.7 Coastguard; m8's m3 refresher anchors and texts updated to match (Pan-Pan 3.1, EPIRB 3.4, contacts 3.7, extinguisher 3.6). Meta: 52 minutes.
- M2.1 gains an "Auckland's local weather" section (sea breeze, funnelling, afternoon build-up, barometer trend) with M2N-01 and [COLIN: local examples]. Meta: 68 minutes.
- M4.7 "Plotter down: getting home" (M4N-01): landmark/transit steering, compass basics, phone app backup, when to slow/call; old lessons renumbered 4.8-4.10 and m9's berthing anchor updated. Meta: 71 minutes.
- M6.6 gains the numbered "Picking up a mooring" procedure (M6N-01) ahead of the existing etiquette text. Meta: 63 minutes.
- M8.5 "Towing another boat" (M8N-01) after Being towed: help vs call, passing the line, bridle, tow length/speed, alongside; DANGER callout "never stand in line with a towline under load"; [VERIFY] on the towing-authority claim. M8.6-8.13 renumbered (MOB gains the "After the pickup" section: cold shock, hypothermia, horizontal positioning, delayed effects, medical link to 8.8). Meta: 68 minutes.

### Not-a-qualification statement (brief B)
Exact wording added in the three places: home page (under the course intro), every module footer, finish.html footer. Logged [VERIFY: legal review] - Colin to have the wording reviewed.

### Section C (practical checklist, quiz gate, version, acknowledge page, annual review) - DEFERRED per Colin
Not built. The WakaOps data notes were NOT written either (they belong to section C).


## Chart symbols + the 440 kg load rule (Colin's addendum, post-restructure)

- Both SBC plotter reference sheets installed in M5.7 The chart: sheet 1 (chart-symbols.png, replaces the earlier graphic with the branded version) and sheet 2 (chart-symbols-2.png, marks/zones/seabed) with its own sub-heading.
- The SF545's load rule added where people-on-board is taught: M1.1 (440 kg all-up, people + gear, VERIFY marker on the plate source) and a short clause in M2.6's lifejacket inventory li. Fuel's inclusion in the 440 kg figure is left to the VERIFY source.
- Logged [VERIFY] items: the load rating (m1.1); the two new chart sheets need no claims.

- The chart sheets' raster rules (no anchoring over cables, no fishing in reserves/prohibited areas, drying-height timing) carry an adjacent [VERIFY] note covering MPI/DOC/bylaw sources - the artwork's claims are part of the course.
- M2.6's what's-on-board para (jacket counts, port-seat stowage, 6 persons, 440 kg) is club-marked; the 440 kg claim there carries its own [VERIFY] marker. The shared lifejacket rule and fitting teaching stay public.

## M6-04 media substitution (Colin)

- The grab bag slot changed from VIDEO to STILLS: `VIDEO - M6-04 grab bag laid out` → `STILLS - M6-04 equipment layout`, filled by `img/M6-04.jpg` (Equipment Layout.png converted, 1800px jpg). The still and the SF545 bag-location/contents block are club-marked.
- Live-verified: the still loads in the slot and the grab-bag text renders (a stray div close that truncated the section was caught and fixed).

## Chart & flag tiles embedded (Colin's tiles, 8 Dec)

- Colin's 30 tile images added to the repo: img/flags/ (6 flag cards: A, B, O, V, W, N-over-C), img/chart-symbols/ (16 chart-symbol cards: soundings → seabed type), img/plotter/ (8 raw Garmin plotter crops). Drive masters live in the TRAINING VIDEOS folder (currently in LISTED and USED VIDEOS, to be moved into Listed and Used images).
- M5.7: BOTH dense reference sheets (chart-symbols.png, chart-symbols-2.png) REPLACED by the full 16-card grid ("The chart symbols, card by card") — the cards carry WHAT IT IS / WHAT TO DO text and cover everything the sheets did, plus underwater rock, shipping channel and seabed type. The sheet files remain in img/diagrams/ and on the Drive as archive.
- M5.8: no separate strip — the channel/cardinal/light cards themselves show the plotter view (a crop strip was tried and removed as a double-up; those three crops removed from img/plotter, masters on the Drive).
- M5.9: the anchorage, fishing-prohibited, isolated-danger, rock and seabed-type cards shown directly (a crop strip was tried first and removed as a double-up of the cards; all plotter crops removed from img/plotter, masters on the Drive).
- All 16 chart-symbol cards are embedded once, in M5.7; M5.9 re-shows the five that match its topics (anchorage, fishing, isolated danger, rock, seabed); no bare plotter crops remain in the course.
- M5.10: the six-flags table replaced by the six flag-card tiles (same meanings plus what-to-do actions). The divers-flag paragraph, its two SVG diagrams and the red-flag paragraph removed — covered by the A and B cards (the 200 m / 5 kn diver-flag rule stays in Lesson 5.2). The M3-05 slot ("flag cards + phonetic list") is removed as filled — the flag cards are the tiles and the phonetic list is taught in M3.1. MEDIA-MAP updated to LOADED (stills).
- New .tilegrid CSS class in m5.html (auto-fit columns, single column on mobile).
- Horn signals split out of 5.10 into their own Lesson 5.11 (≈ 3 min) after the flags lesson; 5.10 retitled "Flags" (≈ 3 min). The red-flag knowledge check stays with the flags.

## M3-09/10/11 retakes (Colin, 8 Dec)

- The three marina-run videos replaced with Colin's new takes (Drive: M3-09 (2).mp4, M3-10 (2).mp4, M3-11_1 (2).mp4): Westhaven 111 s, Half Moon Bay 150 s, Gulf Harbour 99 s — 1280x720, now WITH audio (the old takes were silent). CRF 28 web encodes: 4.17 / 5.22 / 3.34 MB. Old takes archived in /tmp/sbc/m3old/.
- M5-06 knot tutorial: the loaded file had NO audio track (the previous session's silent batch dropped it); re-encoded from the Drive master (SBC Knots - Cleat Hitch, Bowline, Fender Hitch.mp4) with the AAC track restored - 3.40 MB, 1280x720. Old silent file archived in /tmp/sbc/M5-06-old-silent.mp4.
- M1-11 safety gear locker: the site now serves the MP4 take ("M1-11 safety gear locker.mp4" in the Drive, 39.8 s) instead of the .mov-derived take (42.3 s). The .mov master stays in the Drive until Colin deletes it. Both encodes archived in /tmp/sbc/.
- M2-04 marine forecast reading: the static 14.6 s hold REPLACED with Colin's re-recorded take (8 s, portrait, phone bezel) - it taps through the marina forecast accordions (Gulf Harbour, Half Moon Bay / Westhaven). The track is a near-silent screen recording. Old hold archived in /tmp/sbc/M2-04-old-static-hold.mp4.

## SBC Brand Guidelines compliance pass (8 Dec)

- Authority: /root/SBC-Brand-Guidelines-Web-and-App.md (taken from live nzsbc.com + the app). Applied to all 13 pages.
- #000435 (deep navy) retired everywhere — header, quiz and footer bands are Blue #003153. Page background is now White #FFFFFF; lesson cards use the official card surface #FFFEF2; hairline borders are Blue at 10% (new --hairline token).
- Muted text on white is Blue at 78% (was 62%); muted on Blue is White at 78%. Orange stays off white text: the module h1 keeps its gold turn only because it sits on the Blue header band.
- Quiz "Not quite" and the danger callout moved off unsanctioned red onto compliant Blue/White tints (the DANGER label carries the alarm).
- Eyebrows: leading dashes removed on every page and in the objectives label.
- Logo shipped: header carries SBC-Rev-descriptor-horiz.svg on the Blue band, footer carries the SBC-Rev mark; the "LOGO LOCKUP PENDING ASSET PACK" note is retired. Assets from the brand kit (img/brand/). Favicon (chevrons alone) still needs a supplied chevrons-only file.
- LAW COLOURS UNTOUCHED: all IALA/flag/light/night diagram colours (#14120E, #000000, #3A3A3A, #F5C542, #C9973B, #B03A2E, #1F6FB2, #1E5FA8, #1F7A44, #7FD8A8, #8A3A2E and the cream canvases) are content, not brand - verified restored from the pre-rebrand tree.
- Known remaining: glossary.html and finish.html use their own older CSS variants - the same token pass was applied, but they have no lesson cards/quiz to restyle.
## 2026-12-08 (later) - GATED BUILD: the testable copy (96 micro-pages, staff-only)
- tools/split_generator.py: reads the course HTML, splits each lesson at its video slots and subsections, emits one micro-page per topic (3-7 min reading+video) into gated/dist/ + a module map + manifest.json. Content source of truth remains the course repo - the gated build is ALWAYS regenerated, never hand-edited.
- Watch-gate: Continue locked until the page's video reaches >=90% watched or fires ended (verified in browser: seek to 95% unlocks; pages without video unlock immediately). Progress in localStorage per page until the progress spine lands.
- Every page: <meta name="robots" content="noindex,nofollow">; the build is unlinked from all public pages - staff access control is server-side (Nginx basic auth), see GATED-BUILD.md for deploy + green-light steps.
- Verified in browser: video loads, gate bar fills from timeupdate, unlock at >=90%, Continue navigates the page sequence (p-1-1-1-2 -> p-1-1-2-1), module map lists all 96 pages. Brand CSS travels with the build (navy band, gold em, Space Mono eyebrows, cream cards).
- Build artifact (gated/dist/) is gitignored; commit the tool only.
- CORRECTION (same day, later): the watch-gate as first shipped tracked the FURTHEST playback position, so seeking to the end unlocked the page - and the browser "verification" used exactly that seek, which proved the loophole, not the gate. Rebuilt as watched-time coverage: played intervals are merged (sbc.cover.* in localStorage), 2s-gap seek jumps are excluded from coverage, unlock requires >=90% GENUINE coverage (ended alone no longer unlocks). Re-verified in browser: seek to the end keeps the page locked at 0%; real playback accumulates coverage (5% -> 92%) and unlocks at >=90%; the interval log confirms skipped ranges are not counted. Also fixed: the video element was rendered twice on video pages (content + vid_block) - now once. Access wording fixed in GATED-BUILD.md: /training/ staff-only status is UNVERIFIED until the Nginx basic-auth rule is installed and tested on the VM; the noindex meta is discoverability only, not access control.

## 17 Dec 2026 — master (2) sync + gap content

Source: `SBC-Skipper-Course-content-MASTER-2026-12-10 (2).docx` (delta vs its
parent `12-10 (1)`; full audit with per-line detail and open questions in
`_master-merge/v4/AUDIT-2026-12-17.md`).

- Applied Colin's finalised edits across m1/m2/m6/m7/m8/m9 (~40 deltas): 18-or-older
  authorised skipper, SBC-Operations-first policy across the ladder/m8/m9 (+ m3.7
  alignment, quiz M6-Q31), towing-approval rewrite, grounding checklist renumber,
  late-back/plotter procedure, measuring mats, HPA fines, overnight and mooring
  wording, Maritime-Radio hourly forecasts.
- NEW Lesson 2.9 "Operational areas & restricted areas" (app-guide anchored, no
  boundary geometry); M2 duration 68→73 min, objectives updated.
- NEW media slot M9N-04 (lesson 9.3 docking); M9N-03 (9.5 checkout) and M7N-01
  (7.5 caulerpa) slots already wired — drop files at `vid/M9N-04.mp4`,
  `vid/M9N-03.mp4`, `img/M7N-01.jpg` to load them.
- m1: removed the annotated-photo knowledge check per the doc.
- OPEN-QUESTIONS #1 (tow-call policy) RESOLVED by the new master; audit lists 4
  new open questions (rode spec, 8.7 policy wording, 2.9 boundary geometry,
  overdue-trigger phrasing).

## 17 Dec 2026 (PM) — Colin's rulings applied
- **Rode spec settled: 10 m chain + 50 m rope.** m6 6.2/6.4/6.8 body, KCs and
  takeaway reworded to rode (chain+rope); quiz M5-Q01 answer → "Chain plus rope
  warp", M5-Q05/06 stems → scope/rode, M5-Q22 → "A shackle - into the chain".
  Open question #1 from the audit CLOSED.
- **8.7 grounding policy confirmed** (SBC Operations first for non-urgent; the
  ladder and 8.10's Channel 16 remain the immediate-danger paths). Open
  question #2 CLOSED.
- **2.9 maps:** Colin will add the operational-area maps himself; lesson text
  stays app-guide-anchored until then. Open question #3 stays open for the maps.
- **2.8 rewritten** (site + master doc) to "Always have multiple means of
  contact": Trip Report filing/close paragraphs removed; plotter link is a
  safety layer, NOT a substitute for a working communications device; KC3
  answer corrected ("No — you have one"); the 15:20-close KC removed; objectives
  and takeaway updated; M2 quiz items M2-Q27/28/29 removed (untaught), bank 29→26.
- **9.7 rewritten** (site + master doc) to "Close your trip": overdue-prevention
  sentence kept, 30-minute Trip Report close sentence dropped; marina checklist
  and thank-you kept. m3.7 Trip Report bullet now states the procedure directly
  (no dead Lesson 2.8 reference); m2.3 keeps its Trip Report sentence.
- **Distances updated** (m1 + master doc): Kawau from Gulf Harbour 17 nm ~18 L
  40–50 min; Rakino from Westhaven 14.5 nm ~15 L 45 min; Motuihe from Half Moon
  Bay 2.7 nm ~4 L 25 min.
- **Master docx updated in place** (`SBC-Skipper-Course-content-MASTER-2026-12-10 (2).docx`,
  backup at /tmp/sbc-up/MASTER-backup-2026-12-17.docx): 2.9 lesson + M9N-04 slot
  line inserted, 2.8/9.7/3.7/rode/distances synced, KC3 fixed. Colin to add the
  2.9 maps in Word.
- **Doc-vs-site sweep** (`_master-merge/v4/SWEEP-NOTES.md`): one genuine gap
  found and applied (2.1 "they are different"); everything else classified as
  rulings/repairs/trivial phrasing.
