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

## Deploy: nzsbc.com/training (STAFF ONLY until green light)

1. Copy `gated/dist/` to the Oracle VM, e.g. `/var/www/training/`
2. Nginx: serve it behind basic auth (add inside the nzsbc.com server block):

```nginx
location /training/ {
    auth_basic           "SBC staff only";
    auth_basic_user_file /etc/nginx/.htpasswd_sbc;
    alias /var/www/training/;
    index index.html;
}
```

Create the staff password file on the VM:

```bash
sudo htpasswd -c /etc/nginx/.htpasswd_sbc colin   # repeat without -c for each staff member
sudo nginx -t && sudo systemctl reload nginx
```

3. Verify: `https://nzsbc.com/training/` asks for staff credentials; the map
   lists all modules.

**Invisibility**: every page ships `<meta name="robots" content="noindex,nofollow">`
and there are no links to it from any public page — search engines never see it.

## Green light (when you open it to members)

1. Remove the `auth_basic` block (staff-only layer) — members then hit the real
   gate: the SBC-login check (pending the WakaOps auth endpoint design).
2. Progress moves from localStorage to the WakaOps Postgres schema
   (heartbeat + quiz-submit endpoints) — the spine work.
3. Re-index only if you ever WANT it in search (it should stay out).

## Gate rules (current defaults)

- Watch ≥90% of the page's video (or it plays to the end) → Continue unlocks.
- Pages without a video unlock immediately.
- Progress lives in `localStorage` per page until the spine lands — clearing
  browser data resets it (acceptable for the staff test).
