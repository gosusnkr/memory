---
id: a_bootstrap_endpoint_mints_admins_forever
title: "An endpoint that creates the first administrator is an unauthenticated admin factory"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-11-03
tags: [bootstrap, authorization, admin, cli]
supersedes: []
source_ids: []
---

## Claim
Create the first privileged account from a command that requires local or operator access -
a CLI, a migration, a seeded record - never from an HTTP endpoint. An endpoint that mints the
first administrator must be reachable without authentication, because at that moment no
credential exists, and whatever guard is meant to close it afterwards is a second mechanism
that can fail open.

## Why
The usual guard is "only when no administrator exists yet", which is a condition on mutable
state. Any path that empties or bypasses that state - a restore from an empty backup, a fresh
database in a shared deployment, a tenant with no users, a bug in the count - reopens an
unauthenticated route to full privilege. A CLI has no such condition: reaching it already
requires the access that the account would grant.

## Apply when
- designing first-run setup, onboarding, or tenant creation
- a route is protected by "only if no user exists"
- a deployment needs an initial credential before anything can authenticate
- reviewing any endpoint that can raise privilege

## Evidence
Decided 2026-11-03 for a control plane with bearer-token principals: bootstrap is CLI-only,
and the same reasoning rejected a fallback header that would have identified the actor when
no token was present, because a fallback is the fail-open shape an earlier measurement had
already found in a tool allowlist.

## Anti-pattern
Shipping a setup route and planning to disable it after the first use.
