---
id: aoe_needs_a_hostname_not_a_path
title: "Agent of Empires cannot be served under a path prefix"
kind: memory
tier: 2
topic: estate/ingress
status: active
measured_on: 2026-10-13
tags: [ingress, nginx, routing, aoe]
supersedes: []
source_ids: []
---

## Claim
Route Agent of Empires by `server_name` on its own hostname, not under a `/aoe` path prefix on
a shared host. Any component whose assets, API routes and websockets are root-absolute gets a
hostname; only components with configurable base paths get a path.

## Why
AoE emits absolute URLs everywhere and has no base-path setting. `src/server/router.rs` serves
`/api/sessions`, `/sessions/{id}/acp/ws` and `/sessions/{id}/terminal/live-ws` at the root;
`web/vite.config.ts` sets no `base`, and `web/index.html` hardcodes `/manifest.json`,
`/assets/{*path}` and `/fonts/...`. The SPA fallback serves `index.html` for any unmatched
path, so a wrong prefix does not 404, it silently returns the AoE shell. Making `/aoe` work
would need `sub_filter` body rewriting plus `proxy_redirect` plus an injected `<base>`, which
also fights the shipped CSP of `script-src 'self'` with no `unsafe-inline`.

## Apply when
- putting a vendored web application behind a shared reverse proxy
- choosing between path routing and host routing for a new service
- a proxied SPA loads but its assets 404 or resolve to the wrong origin

## Evidence
Measured 2026-10-13 against the AoE source during Threat Machina Phase 1 ingress design, and
recorded in `docs/phase1/ingress-design.md`. The upstream project itself documents the
`--auth=passphrase --behind-proxy` deployment behind TLS on its own host.

## Anti-pattern
Assuming a `location /x/ { proxy_pass ...; }` block is enough because the proxy returns 200.
