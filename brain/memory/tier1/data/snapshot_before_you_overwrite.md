---
id: snapshot_before_you_overwrite
title: "Snapshot a derived column before you change how it is written"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-07
tags: [data-model, derivation, history, migrations]
supersedes: []
source_ids: [before_you_change_a_derived_value_snapshot_it_one_column_written_once_is_unrecon, qanas_engine_severity_discarded_at_ingest, qanas_stores_one_severity_column_judging_a_finding_overwrites_what_the_engine_sa]
---

## Claim
If a column is written once at creation and later interpretation depends on how it was produced, copy it to a new column before changing the producer. A single overwritten column cannot be reconstructed, and the old meaning disappears for every existing row.

## Why
Derived columns silently carry a mixture of provenances: some rows were written by one rule, some by another, and nothing in the row says which. When the rule changes, history becomes uninterpretable - comparisons across time measure the rule change rather than the system. The snapshot costs one migration beforehand and is impossible afterwards.

## Apply when
- Changing how a stored, derived value is computed
- A single column holds a value that may come from more than one process
- Planning a re-scoring, re-classification, or re-rating of existing records
- Reporting trends that span the date a derivation changed

## Evidence
Measured: one severity column was written once at ingest and held the adjudicated value where adjudication ran and the raw producer value where it did not. Records that bypassed adjudication therefore carried the raw value under the same name, so no later query could separate the populations, and the original producer value had never been stored anywhere else.
