# AUDIENCE-MAP.md - club-only blocks (data-audience="club")

Build switch: add class `no-club` to `<body>` to hide every marked block for a public build. Currently OFF - the site shows all blocks.

| Module / page | Block | Why club-only |
|---|---|---|
| M0 intro | Welcome aboard (fleet, three marinas) + How a booking works | booking flow, lockbox, marina names |
| M0 how-course-works | "practical club induction, not a qualification" | club programme detail |
| M1 1.1 | Battery switch panel li | SF545-specific hardware |
| M1 1.3 | 130-litre tank / fuel figures para | SF545 fuel specifics |
| M1 1.1 | Windlass li | SF545-specific hardware |
| M2 2.2 | Times and Heights app li (tide lookup in Charts page) | SBC app feature |
| M2 2.4 | Operating bands table + management para | club operating rules |
| M2 2.5 | App check-in inline block | booking flow / lockbox |
| M7 7.1 | "On SBC boats it's stricter: 16 or older..." sentence | club rule stricter than law |
| M7 7.3 | Whole fishing-on-an-SBC-boat lesson (bait board, Kai Ika) | club kit and policy |
| M7 7.7 | Today's operating limit li | club operating rules |
| M8 8.12 | Club return-times span (overdue procedure) | club booking terms |
| M9 (all) | Every lesson + intro | entirely club content (fuel dock, wash-down, check-out, defect reporting, trip report) |
| finish | Practical session / Waka Ops sign-off block | club programme detail |

M1: ALL lessons marked club (1.1, 1.3-1.7 + intro) per brief 4.2; lesson 1.2 (The engine & drive) is SPLIT - the general outboard basics stay shared (what a kill cord does, tell-tale, trim up/down concept, steering check practice) and eight SF545-specific blocks are club-marked (Yamaha 115 HP para, kill-cord location, display-data clause, two-switch layout, bait-board clearance, steering para, both checks). Verified in-render: with body.no-club the shared text remains and the specific blocks hide. M4.1 SBC RULE callout and M6.2 windlass/chain-counter/safety-clip li are marked. M9.2's fuel-dock electrics bullet carries [COLIN: confirm fuel-dock electrics SOP] pending the club answer.

Everything unmarked is shared seamanship (rules of the water, buoyage, weather, VHF basics, emergencies) and ships in the public build.

Also marked: M4.1 SBC RULE callout (club underway conditions); M6.2 windlass-on-the-bow / chain-counter / safety-clip inventory li (SF545 hardware - the technique paragraphs stay shared).

Still open at the detail pass: m1 remaining SF545 locker locations (under-port-seat lifejacket stowage note in 2.6's inventory para is shared knowledge with club specifics), the shore-base phone numbers if any are added to pages.
