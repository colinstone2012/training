# GATED BUILD — staff-only micro-page course

The gated build turns the course into one topic per page (96 micro-pages) with a
watch-gate: **Continue stays locked until the page's video has been genuinely
watched to ≥90% coverage** (played intervals; seeking ahead does not count).
This is the testable copy of the whole learning experience.

## Regenerate (after any content change)

```bash
python3 tools/split_generator.py --site . --out gated/dist
```

Deploy (token read from the secure file; account ID set so wrangler skips the
`/memberships` lookup that fails on Pages-scoped tokens):

```bash
CLOUDFLARE_ACCOUNT_ID=3b92d5ee899c11de927021c8e0507347 CLOUDFLARE_API_TOKEN=$(cat /var/www/.cf-pages-token) npx wrangler@3 pages deploy /var/www/training --project-name=sbc-training --branch main --commit-dirty=true
```

Reads the course HTML, emits `gated/dist/` (pages + `manifest.json` + map
`index.html` + `vid/` `img/`). The build contains **no content of its own** —
it is always regenerated from the course, never hand-edited.

## Deploy: training.nzsbc.com via a dedicated Pages project + hostname Access (STAFF ONLY until green light)

**Access status: ENFORCED (verified).** The gate is live at the edge on
`training.nzsbc.com`, `sbc-training.pages.dev` and per-deploy `*.pages.dev`
preview hosts: logged-out requests 302 to Cloudflare Access on all of them,
including the encoded-path probes (`/%2F`, `/vid%2F…`, `//…`, `/./…`,
uppercase host). `/%2e%2e/%2e%2e` returns **400** — an exception to the 302
expectation; it has returned the identical 400 on every check since 14 Dec
2026 (including the 14 Dec green run) and serves no content, but it has not
been verified where the rejection happens. Latest full
re-check: **18 Dec 2026**, after the 18 Dec deploy (`9783a929` preview).
**Authenticated checks (allowlisted staff login → watch-gate; non-allowlisted
email rejected) were last verified 14 Dec 2026; the Access config has not
changed since.** `/var/www/training/` on the dev box mirrors the deployed
project (174 files after 18 Dec) and is refreshed by every deploy.

Why a separate project (not `nzsbc-web/public/training/`): an Access app on
the **whole hostname** has no path component to disguise (encoding, case,
double-slash tricks), closing the path-gating bypass class outright; it also
keeps 98 MB of video out of the marketing repo and decouples deploys.

1. **Inventory existing Access apps first** — whether any app covers
   nzsbc.com or pages.dev hostnames is unverified; inspect before creating,
   reuse/extend rather than duplicating.
2. **Access apps (whole-hostname only, no path rules):**
   - `training.nzsbc.com` — the learner URL. Session 730h. Policy includes
     copied from the **dev colindev app** (`1b6521e3-…`): domains
     `windscreamerboatclub.com` + `tillered.com` AND every individually
     allow-listed staff personal email (per-email rules do not copy — diff
     after creating or those staff are silently locked out).
   - The pages.dev hostnames — follow Cloudflare's documented sequence
     (developers.cloudflare.com/pages/platform/known-issues, "Enable Access
     on your *.pages.dev domain"):
     (1) Workers & Pages → project → Settings → **Enable access policy**
     (creates the app for preview deployments);
     (2) Zero Trust → Applications → open that generated app → Configure →
     under Public hostname **delete the wildcard `*` from the Subdomain
     field** → Save (rename the app if it errors) — this secures
     `sbc-training.pages.dev` itself;
     (3) back in Pages → Settings → **re-enable the access policy** — this
     recreates the preview app;
     (4) verify TWO Access apps now exist: one for the `sbc-training.pages.dev`
     hostname and one for `*.sbc-training.pages.dev` previews — and set/verify
     BOTH policies' includes to the same staff list as the custom-domain app
     (a generated policy may be empty or default).
   - **Ordering constraint:** bind the custom domain BEFORE creating its
     Access app — a domain with an Access policy already on it cannot be
     added as a Pages custom domain. And the custom-domain app must exist
     before staff visit: without it, "an Access authentication will render
     but not work" for custom-domain visitors.
   - The `admin_users` auto-sync covers only the existing prod WakaOps app —
     these apps' policies are static until added to the sync.
3. **Pages project** `sbc-training` (direct upload) + custom domain
   `training.nzsbc.com` (same Cloudflare account/zone). Deploy with
   `--branch main` so production-only deploys; previews stay gated regardless.
4. **Deploy from the dev box:** `wrangler pages deploy /var/www/training --project-name=sbc-training`
5. **Verify every hostname logged out** (real URLs, expect 302 to
   cloudflareaccess.com, never 200/206): `https://training.nzsbc.com/`,
   `.../vid/M1-01.mp4`, `https://sbc-training.pages.dev/`,
   one `<hash>.sbc-training.pages.dev` preview URL. **Plus the encoded-path
   probes on the gated host** — because Access evaluates before origin, even
   invalid paths must 302 to Access; a 404/200 on any of these means the edge
   let a request through to origin: `/%2F`, `/vid%2FM1-01.mp4`, `//vid/M1-01.mp4`,
   `/./vid/M1-01.mp4`, `/%2e%2e/%2e%2e`, and an uppercase-hostname variant.
   Allowlisted staff email → course map + working watch-gate; a personal email
   not on the list → rejected. Only after all of these pass is the route
   "staff-only".
6. **Redirect:** `nzsbc.com/training` → `https://training.nzsbc.com/` (a
   `_redirects` entry in nzsbc-web or an account-level Bulk Redirect — the
   target is gated, so the redirect is harmless). The course never touches
   `nzsbc-web`'s repo or deploys.
7. **CSP:** no coupling to the marketing site's `_headers`; the project stands
   alone (inline scripts, Google Fonts, self-hosted mp4 all fine).
8. **Green light (members later):** swap the gate — a Worker in front of the
   project (or SSR) validating the WakaOps member JWT (`sbc_portal` cookie /
   Bearer, the `/portal/*` pattern). Access remains for staff. Progress posts
   to new WakaOps endpoints (explicit GRANTs for new tables).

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
