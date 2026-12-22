---
id: threat_machina_control_network_is_single_homed
title: "Nothing is dual-homed into the control network"
kind: memory
tier: 2
topic: estate/containment
status: active
measured_on: 2026-10-10
tags: [containment, networking, docker, worker]
supersedes: []
source_ids: [tm-phase0-tooling-lessons, tm-ingress-exposure-rule-and-no-mcp]
---

## Claim
Every container on `threat-machina-control_default` stays single-homed, and the worker keeps
`--cap-drop ALL`. The ingress is deliberately not attached to the control network, and
`deploy/ingress/verify.sh` asserts that separation - do not "fix" it. Reach Postgres through
a container on that network addressed by service name, never from the host.

## Why
This was measured rather than assumed: a dual-homed peer on this host does forward packets
(`ip_forward=1`), and a test router reached host SSH from the control network. The worker is
stopped from doing the same only because it lacks `NET_ADMIN`, so the capability drop is
load-bearing and not hygiene. An internal network also silently suppresses a `ports:` key, so
a container that looks published may not be - and the reverse mistake, attaching the ingress
to the control network, would put an internet-facing process one hop from Postgres.

## Apply when
- adding a container that needs to talk to the control plane
- wiring a proxy, exporter, or debugging tool into an existing stack
- a `ports:` declaration appears to have no effect
- tempted to attach a second network to make connectivity easier

## Evidence
Measured 2026-10-10: a dual-homed peer forwarded between networks and reached host SSH. The
worker containment suite `deploy/worker/verify-containment.sh` reports 44/44 with a worker
token and 43 plus one skip without, and includes a falsifiable section that fails if the
containment is removed.

## Anti-pattern
Adding a second network to a container because a connection refused error is easier to fix
that way.
