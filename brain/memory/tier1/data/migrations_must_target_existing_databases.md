---
id: migrations_must_target_existing_databases
title: "A column added only to the create statement is absent forever on existing databases"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-02
tags: [migrations, schema, sqlite, testing]
supersedes: []
source_ids: [a_column_added_only_to_create_table_is_absent_forever_on_every_existing_database]
---

## Claim
Schema changes must be written as migrations that run against databases already in production, and the migration must be tested starting from a realistic old version, not from an empty database. A column added only to the create-table path, or inside a version block that existing databases have already passed, never reaches them.

## Why
Tests usually build a fresh database, which executes the create path and therefore sees every column. Production databases take the migration path, which is the only one that matters and the only one not under test. The resulting failure is permanent and silent: queries referencing the column error or return nothing on exactly the installations that hold real data.

## Apply when
- Adding a column, index, or constraint to an existing schema
- Reviewing a migration guarded by a version comparison
- A feature works locally and fails on every long-lived installation
- Setting up test fixtures for database code

## Evidence
Measured: two distinct classes of dead migration in one codebase, both green in tests. One added a column inside a block guarded by a version check that every existing database had already passed, so it was unreachable. The other added the column only to the create statement. Tests migrated a fresh database from version zero, so both paths looked correct.
