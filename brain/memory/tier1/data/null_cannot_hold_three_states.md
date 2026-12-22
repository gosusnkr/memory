---
id: null_cannot_hold_three_states
title: "Null cannot hold three states: record the source of a value next to the value"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-08
tags: [data-model, "null", provenance, backfill]
supersedes: []
source_ids: [back_fill_with_a_source_column_derived_none_and_unknown_are_three_states_null_ca, reviewing_a_new_enum_column_a_provenance_value_is_not_a_presence_value_the_happy, a_scope_field_on_historical_rows_must_read_not_recorded_and_a_new_rule_must_not_, prefer_the_append_only_receipt_over_the_last_write_wins_column_and_split_unknown]
---

## Claim
When a value can be absent for different reasons - never applicable, not yet derived, derived by inference, erased - store the reason in its own column rather than overloading null. Back-fill writes a source value alongside the value, historical rows read as "not recorded" rather than being retro-labelled, and a new rule must not be applied backwards to rows that predate it.

## Why
Null is one symbol for every path that failed to produce a value, so downstream code cannot distinguish "there is nothing to know" from "we did not look" or "we guessed". Once a back-fill writes inferred values into the same column as measured ones, the distinction is destroyed permanently and every later audit inherits the ambiguity. A separate source column is cheap before the write and impossible afterwards.

## Apply when
- Designing a column whose value may be missing for more than one reason
- Back-filling historical rows from an inferred or derived source
- Reviewing a new enum column before the migration is written
- An audit cannot tell absence from erasure

## Evidence
Measured during a repository-identity back-fill: of 95 records with no identity, 16 never had one and 78 were derivable from other stored data. Writing the derived values into the same column would have made the two populations indistinguishable, so a source column was added first. A separate review of a proposed enum found three defects in the literals, including a default that merged two different unknowns into one value.
