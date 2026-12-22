---
id: replace_semantics_fire_cascades
title: "A replace is a delete plus an insert: it fires every cascade attached to the row"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-05
tags: [sql, sqlite, cascades, data-loss]
supersedes: []
source_ids: [sqlite_insert_or_replace_is_delete_insert_so_it_fires_every_on_delete_cascade]
---

## Claim
Upsert syntax that is implemented as delete-then-insert removes dependent rows through foreign keys with cascade delete, even when the new row is identical in every relevant field. Use an explicit update, or an upsert form that updates in place, when child rows must survive.

## Why
The engine implements the conflict resolution by removing the conflicting row first, so every cascade rule attached to that row fires before the replacement exists. From the application's point of view the parent write succeeded and the children vanished, which looks like a bug in the child writer rather than in the parent write.

## Apply when
- Writing a parent record that already exists
- Child rows disappear and the code that writes them looks correct
- Reviewing a convenience upsert in code that owns a parent table
- Designing cascade delete on a table that is written repeatedly

## Evidence
Measured while fixing a loss of dependent rows: the preservation fix kept failing until the real destroyer was found - the parent write used replace-on-conflict, which deletes and reinserts, so with foreign keys enforced every cascade attached to the parent fired on each ordinary update.
