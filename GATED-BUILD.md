# GATED BUILD — staff-only micro-page course

The gated build turns the course into one topic per page (96 micro-pages) with a
watch-gate: **Continue stays locked until the page's video has been genuinely
watched to ≥90% coverage** (played intervals; seeking ahead does not count).
This is the testable copy of the whole learning experience.

## Regenerate (after any content change)

```bash
python3 tools/split_generator.py --site . --out gated/dist
```

Reads the course HTML, emits `gated/dist/` (pages + `manifest.json` + map
`index.html` + `vid/` `img/`). The build contains **no content of its own** —
it is always regenerated from the course, never hand-edited.

## Deploy: nzsbc.com/training via Cloudflare Pages + Access (STAFF ONLY until green light)

**Access status: NOT YET ENFORCED.** Files sit ready at `/var/www/training/` on
the dev box (160 files, identical to `gated/dist`). On this stack there is no
nginx — the gate is **Cloudflare Access at the edge**, and it must exist BEFORE
the files are committed (Pages serves `public/` to anonymous visitors, and
static assets bypass middleware entirely).

1. **Access app FIRST** (Cloudflare Zero Trust → Access → Applications, account
   `3b92d5ee…`): self-hosted app, domain `nzsbc.com`, path `/training`
   (covers `/training` and `/training/...`; path-segment matched). Session 730h.
   Copy the include rules from the **dev colindev app** (`1b6521e3-…`):
   domains `windscreamerboatclub.com` + `tillered.com` AND the individually
   allow-listed staff personal emails (per-email rules do not copy — diff after
   creating, or staff on Gmail/Hotmail are silently locked out). The
   `admin_users` auto-sync covers only the existing prod WakaOps app, not this
   one — its policy is static until added to the sync.
2. **Gate the previews in the same change** — anything under `public/` is
   reachable on `<branch>.nzsbc-web.pages.dev` and per-deploy `<hash>` URLs
   (not redirected). Switch on the Pages project's **preview-deployment access
   policy** (or add an Access app on `*.nzsbc-web.pages.dev`). The production
   `nzsbc-web.pages.dev` host is safe: it 301s every path to nzsbc.com.
3. **Add the files:** copy `/var/www/training/*` into `nzsbc-web` at
   `public/training/`, commit to `master` — the push auto-deploys. (98 MB of
   video enters the marketing repo permanently — accepted tradeoff for this
   URL. Largest file is under the 25 MiB Pages limit.)
4. **Verify (real URLs only) — all four surfaces, logged out:**
   `https://nzsbc.com/training/` → Access login (302 to cloudflareaccess.com),
   never 404/200; a video file logged out (`/training/vid/M1-01.mp4`) → also
   Access; `https://nzsbc-web.pages.dev/training/` → 301 to nzsbc.com (then
   behind Access); a branch-preview and a per-deploy `<hash>` URL under
   `/training/` → Access login via the preview policy. The preview toggle
   covers **preview URLs only** — it is not a substitute for the redirect on
   the production pages.dev host or for the app on nzsbc.com. Allowlisted
   staff email → course map; a personal email not on the list → rejected.
5. **CSP:** the current build (inline scripts, Google Fonts, self-hosted mp4)
   fits the site-wide `_headers` CSP. No `/training/*` `_headers` block needed
   unless iframe-based players (YouTube / Cloudflare Stream) are ever added —
   then copy the `/admin/*` pattern (`! Content-Security-Policy` first).
6. **Green light (members later):** replace Access for members with a
   Worker/SSR route validating the WakaOps member JWT (`sbc_portal` cookie, the
   `/portal/*` pattern) — static files cannot be gated by middleware, so this
   is a Worker in front or SSR-served files. Access can remain for staff.
   Progress posts to new WakaOps endpoints (explicit GRANTs for new tables).

**Never** assume nginx/htpasswd on the path to nzsbc.com, and never verify with
`curl https://127.0.0.1 -H "Host: ..."` — only real URLs prove anything here.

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
