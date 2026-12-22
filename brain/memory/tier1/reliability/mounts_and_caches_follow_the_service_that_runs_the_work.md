---
id: mounts_and_caches_follow_the_service_that_runs_the_work
title: "Attach caches and volumes to the service that performs the work"
kind: memory
tier: 1
topic: reliability
status: active
measured_on: 2026-10-08
tags: [containers, caching, deployment, configuration]
supersedes: []
source_ids: [a_cache_mounted_on_the_wrong_compose_service_is_destroyed_by_every_force_recreat, qanas_grype_db_coldstart_missing_volume_on_webhook]
---

## Claim
Check which container actually executes the work before deciding where a cache, database, or data volume is mounted. A volume on a service that is never started gives the appearance of persistence while the real worker rebuilds its state - or loses it - on every recreate.

## Why
Multi-service definitions often include a command-line service for the same image, and it is easy to attach storage there. The running worker then has no mount, so its cache lives inside the container layer and is discarded by every forced recreate. Behaviour looks like a slow cold start rather than a misconfiguration, and it repeats after each deployment.

## Apply when
- A worker has a cold start or re-downloads data after every deployment
- Reviewing a compose or orchestration file with optional or profile-gated services
- Adding a persistent cache to a containerised component
- State disappears on recreate but the volume exists

## Evidence
Measured: a database cache volume was mounted on a command-line service that was never started by the normal bring-up, and not on the service that ran the work in-process. Every forced recreate destroyed the cache, and the engine paid a cold start on each deployment, which eventually killed it inside its own timeout.
