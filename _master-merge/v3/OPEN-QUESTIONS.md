# Open questions from the 14 Dec rebuild — decisions needed from Colin

> **17 Dec update:** the 17 Dec master (`SBC-Skipper-Course-content-MASTER-2026-12-10 (2).docx`)
> resolved #1 — L8.2 now opens the ladder with "if there is no immediate danger,
> call SBC Operations first". The routine-assistance bullet (m3.7, m8.2, m8.4),
> the m3.7 knowledge check and quiz M6-Q31 were aligned to the same order
> (Ops first, Coastguard *500/0800 BOATIE as fallback). See
> `_master-merge/v4/AUDIT-2026-12-17.md`.

## 1. Non-urgent help: who is called first? (RESOLVED 17 Dec — see note above)

Per-module detail: `_master-merge/v3/site/moduleN-notes.md`. Committed wording is
NOT patched where a decision is pending; the site text carries both sides of these
tensions until you rule.

## 1. Non-urgent help: who is called first? (safety policy — decide before members use this)
The rebuild adopted team wording in three places that now disagree:
- **L3.7 (m3.html)**: "SBC run an operations line available when boats are on the
  water. If not an emergency, call the Operations team first." — team sentence,
  adopted.
- **L3.7 bullet + knowledge check (m3.html)**: "Non-urgent assistance, such as
  breakdown or tow: *500 or 0800 BOATIE" / check answer "Coastguard on *500 or
  0800 BOATIE. Let SBC know." — retained live/12-10 wording.
- **L8.3 (m8.html)**: engine-failure tow = "first call SBC Operations shore base
  (after hours: 09 475 6444)" — team-wins conflict adopted; but the same page's
  distress ladder still leads "Routine assistance (no urgency): Coastguard *500
  or 0800 BOATIE" and quiz M7-Q12 now expects SBC-first for a tow.

The team doc's garbled drafts hint at intent — Operations first for non-urgent,
the Coastguard ladder "if the Operations team is not available" — but those drafts
were unusable and were not repaired (no invention). Rule on ONE policy
(Operations-first with Coastguard as fallback, or Coastguard *500 first with SBC
informed) and the affected bullets, knowledge check and quiz answers get aligned
in one pass.

## 2. M8 tow-call conflict was not in the 14 Dec report
RULINGS §1 cites the 8.3 SBC-first tow call as a team-wins example, but the
paragraph is not among the report's 30. Confirm the adoption (currently live in
the rebuild) and add it to the report for tracking.

## 3. Other wording decisions parked with the module audits
- **M6.2 rode**: doc's "10 m of chain and 50 m of rode" vs live all-chain — doc
  garbled, live wording kept.
- **M1.3 "emergency fuel shut-off"**: adopted as flagged conflict #81, but this
  claim was removed earlier as unsupported — confirm the boat actually has one.
- **M3.5 handbook bullet**: team wording "»» VHF handbook." drops the Skipper's
  checklist and Collision Regulations references.
- **M5 12-knot zone**: team wording drops the explicit 200 m / 50 m distances
  (still present in the diagram caption).
- **M7.6 opening sentence**: doc lost it in the merge; live Bryde's-whales
  sentence kept.
- **Quizzes**: modules 0/7/9 have no quiz bank (0 is acknowledgement-only; 7 and
  9 are "Quiz coming" placeholders).

## Deploy state (17 Dec update)
- Rebuild committed as `fc32335` and pushed to `origin/main`.
- 17 Dec sync committed as `0151497` and pushed; GitHub Pages built it
  (`colinstone2012.github.io/training/` — public, per Colin's choice).
- `gated/dist` regenerated (95 micro-pages, includes lesson 2.9 + M9N-04) and
  `/var/www/training` synced (100 files).
- Access IS now enforced: logged-out `https://training.nzsbc.com/` and
  `https://sbc-training.pages.dev/` (plus an encoded-path probe) all 302 to
  cloudflareaccess.com — verified 17 Dec.
- **Cloudflare Pages upload still pending**: both `CLOUDFLARE_API_TOKEN` and
  `CLOUDFLARE_NZSBC_TOKEN` in `/root/sealogs/.env` fail the Pages API
  (authentication error 10000 — no Pages scope). Do NOT paste a token into chat
  or onto a command line (shell history records both). On the dev box run
  `umask 077; read -rs -p "Pages token: " T && printf '%s' "$T" > /root/.cf-pages-token && unset T`
  (silent prompt, root-only file), then deploy with
  `CLOUDFLARE_API_TOKEN=$(cat /root/.cf-pages-token) npx wrangler@3 pages
  deploy /var/www/training --project-name=sbc-training --branch main`
