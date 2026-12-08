# GATED BUILD — staff-only micro-page course

The gated build turns the course into one topic per page (96 micro-pages) with a
watch-gate: **Continue stays locked until the page's video reaches ≥90% watched
or ends.** This is the testable copy of the whole learning experience.

## Regenerate (after any content change)

```bash
python3 tools/split_generator.py --site . --out gated/dist
```

Reads the course HTML, emits `gated/dist/` (pages + `manifest.json` + map
`index.html` + `vid/` `img/`). The build contains **no content of its own** —
it is always regenerated from the course, never hand-edited.

## Deploy: training.nzsbc.com via Cloudflare Pages + Access (STAFF ONLY until green light)

**Access status: NOT YET ENFORCED.** The steps below are the implementation —
until the Access app exists and the logged-out checks pass, treat the route as
unverified. Files sit ready at `/var/www/training/` on the dev box.

1. **Access app FIRST** (Cloudflare Zero Trust → Access → Applications, account
   `3b92d5ee…`): self-hosted app on `training.nzsbc.com`, session 730h.
   Copy the include rules from the **dev colindev app** (per-email rules do not
   copy automatically — diff them after creating). Note: the `admin_users`
   auto-sync covers only the existing prod WakaOps app; this new app's policy
   is static until it is added to the sync.
2. **Pages project** (direct upload) + custom domain `training.nzsbc.com`.
   Enable the project's preview-deployment access policy.
3. **Deploy from the dev box:** `wrangler pages deploy /var/www/training --project-name=sbc-training`
4. **Verify:** logged-out → Access login page; allowlisted staff email → course
   map; a personal email not on the list → rejected; a preview
   `<hash>.sbc-training.pages.dev` URL → also gated.
5. **Redirect:** `nzsbc.com/training` → `https://training.nzsbc.com/` (via a
   `_redirects` entry in nzsbc-web or an account-level Bulk Redirect).
6. **Green light (members later):** swap the gate — a Worker/SSR route
   validating the WakaOps member JWT (`sbc_portal` cookie, the portal pattern);
   Access stays for staff or is removed per policy.

**Never** assume nginx/htpasswd on the path to nzsbc.com — Cloudflare Pages has
no server blocks; the gate is Access (edge) or SSR/Worker (originless).

## Gate rules (current defaults)

- **Watched-time coverage**: the page's video must be genuinely watched to ≥90%
  (tracked as played intervals, `sbc.cover.*` in localStorage) before Continue
  unlocks. **Seeking ahead does not count** — skipped ranges are not watched
  time, so jumping to the end does not unlock.
- Pages without a video unlock immediately.
- Progress lives in `localStorage` per page until the spine lands — clearing
  browser data resets it (acceptable for the staff test).
- Known loophole left open (documented, not hidden): tabs stay on the page
  counting coverage while unattended — attention-proofing (heartbeat checks)
  arrives with the progress spine.
