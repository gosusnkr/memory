---
id: per_item_validation_for_batches
title: "One malformed item must never cost the whole batch"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-02
tags: [batch, validation, resilience, ingest]
supersedes: []
source_ids: [per_item_validation_one_malformed_row_must_never_cost_a_whole_batch_engineering_, a_batch_api_get_fails_entirely_when_one_id_in_it_is_deleted_add_errorpolicy_omit, an_ingest_boundary_with_no_concept_of_a_recoverable_rejection_destroys_data_for_]
---

## Claim
Validate and apply batch work per item, and report accepted and rejected counts with reasons. A comprehension that raises on the first bad element, or a remote batch call that fails entirely when one identifier is invalid, converts a small data defect into total loss - and often into a silent one.

## Why
All-or-nothing batch semantics mean the blast radius is the batch size rather than the defect size. The caller usually interprets the failure as "the operation failed", not "one row was bad", so good data is dropped and the real cause is never isolated. The data loss is also correlated with scale: larger batches have a higher chance of containing one bad row.

## Apply when
- Validating a collection of records before storage
- Calling a remote batch endpoint with identifiers from your own store
- An ingest path reports success while records are missing
- Designing an import, sync, or poller loop

## Evidence
Measured: six processing engines each validated results with a comprehension that raised on the first bad element; the caller treated that as an engine failure, so about 200 good results were lost along with the one bad one. A batch fetch of work items returned 200 for two identifiers and a 404 for the whole batch when a third had been deleted, which silenced an entire polling loop until an omit-errors option was set.
