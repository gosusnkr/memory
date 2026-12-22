---
id: index_definitions_constrain_schema_changes
title: "An expression index pins the columns it references, and only a full run finds it"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-09
tags: [sql, indexes, schema, testing]
supersedes: []
source_ids: [an_expression_index_pins_the_columns_it_references_it_blocks_alter_table_drop_co, a_benchmark_that_seeds_thin_rows_profiles_the_wrong_half_trim_coalesce_col_silen]
---

## Claim
Indexes are part of the schema contract: an index over an expression blocks dropping or altering the columns it references, and an expression applied to an indexed column in a query disables the index entirely. Changes to indexes need a full suite run, because targeted tests on the new code path stay green.

## Why
The constraint is enforced by the database at the moment of the schema change, not where the index is defined, so the failure appears in migration tests or in unrelated modules. Equally, wrapping an indexed column in a function makes the stored index unusable and the planner silently falls back to a scan - correct results, order-of-magnitude slower, no error.

## Apply when
- Adding indexes, especially over expressions
- Dropping or renaming a column in a table that has indexes
- A query is slow despite an index that looks right
- Targeted tests pass and the full suite does not

## Evidence
Measured: three expression indexes were added over existing columns, all targeted runs green. The paired full-suite run then showed 25 extra failures on the branch, all caused by the indexes blocking a column drop performed in a migration elsewhere. In a separate benchmark, wrapping a column in trim-and-coalesce in the query disabled every index on it.
