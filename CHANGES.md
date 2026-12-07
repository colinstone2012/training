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
