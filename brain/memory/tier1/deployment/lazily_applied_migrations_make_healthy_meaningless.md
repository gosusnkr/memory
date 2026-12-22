---
id: lazily_applied_migrations_make_healthy_meaningless
title: "A service that migrates on first use can be healthy and un-migrated"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-10
tags: [migrations, deployment, healthcheck, startup]
supersedes: []
source_ids: [tm-phase0-tooling-lessons]
---

## Claim
Find out whether schema migrations run at process start or on the first request that touches
the store. If they are lazy, a freshly deployed process reports healthy with the old schema
still in place, and the first real caller pays for the migration or sees the error. Prove a
deployment by querying the migrated schema, not by reading a startup log or a health endpoint.

## Why
Lazy initialisation builds the store the first time something asks for it. A health endpoint
that does not touch the store never triggers that path, so it answers from a process that has
not yet looked at the database. The window between "container is up" and "schema is current"
is invisible, and any orchestration step that waits for health proceeds into it.

## Apply when
- a container reports healthy immediately after a schema change
- deciding what a deployment gate should query before it proceeds
- a first request after a deploy fails while later ones succeed
- writing a healthcheck for a service that owns a database

## Evidence
Measured 2026-10-10: pending migrations were applied by the store factory on the first request
that needed the store, not at process start. A rebuilt API answered its health route from an
un-migrated database and looked like a successful deployment.

## Anti-pattern
Accepting a green healthcheck as evidence that a migration ran.
