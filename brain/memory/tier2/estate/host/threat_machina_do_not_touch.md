---
id: threat_machina_do_not_touch
title: "Four things on this host that are not yours to change"
kind: memory
tier: 2
topic: estate/host
status: active
measured_on: 2026-11-03
tags: [host, disks, containers, vendored]
supersedes: []
source_ids: [tm-pending-decisions-aoe-cortex-tip]
---

## Claim
Leave these alone without an explicit instruction from the user: `/dev/sda`, a 1 TiB
unpartitioned disk whose use is undecided; the `cortex-tip` stack, which is stopped on purpose
with `restart=no` and its volumes intact; `Design_System/`, a read-only vendored mirror; and
the separation that keeps the ingress off the control network, which `deploy/ingress/verify.sh`
asserts.

## Why
Each of these looks like a defect to an agent optimising locally: an unused disk looks like
free capacity, a stopped stack looks like dead weight, a vendored mirror looks like
unformatted code, and a proxy that cannot reach the application network looks misconfigured.
All four are deliberate states that someone decided, and the decision is not recorded in the
thing itself - only in the handover and here.

## Apply when
- looking for disk space or cleaning up stopped containers
- a verification script asserts something that seems backwards
- about to reformat, prune, restart, or reformat-in-place anything shared
- tidying a repository directory that is not written by this project

## Evidence
Recorded 2026-11-03 in the project handover; the `cortex-tip` containers were stopped and
disabled deliberately on 2026-10-16 with their volumes preserved, which freed ports 8000 and
8080.

## Anti-pattern
Removing something because nothing appears to be using it.
