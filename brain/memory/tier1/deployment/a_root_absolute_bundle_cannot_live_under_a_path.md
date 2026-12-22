---
id: a_root_absolute_bundle_cannot_live_under_a_path
title: "An app with no base-path setting needs its own hostname, not a path prefix"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-13
tags: [ingress, routing, proxy, spa]
supersedes: []
source_ids: [tm-ingress-aoe-base-path-blocker]
---

## Claim
Before routing a web application under a path prefix on a shared proxy, check that it has a
configurable base path. If its asset URLs, API routes, and websocket paths are root-absolute,
give it its own hostname. Rewriting the prefix in the proxy is not a smaller change than
adding a DNS name; it is a larger one.

## Why
A bundle built with no base setting emits absolute URLs, so the browser resolves them against
the origin root and misses the prefix entirely. Making the prefix work then needs response
body rewriting, redirect rewriting, and an injected base element - and a shipped
content-security policy of script-src 'self' blocks the injection. Worse, a single-page app
usually serves its index for any unmatched path, so a wrong prefix does not return 404. It
returns the other application's shell with status 200, and the mistake looks like a working
route until a user tries to log in.

## Apply when
- putting a vendored or third-party web application behind a shared reverse proxy
- choosing between path routing and host routing for a new service
- a proxied page loads but its assets 404 or load from the wrong origin
- a proxy returns 200 for a path that should not exist

## Evidence
Measured 2026-10-13 while designing a single ingress for three applications. One application's
router served its API and websocket routes at the root, its build set no base, its index
hardcoded root asset paths, and its fallback route served the index for every unmatched path.
The vendor documented a reverse-proxy mode with a mandatory allowed-host flag and no
path-prefix option at all.

## Anti-pattern
Treating a 200 from a `location /x/` block as proof that the prefix works.
