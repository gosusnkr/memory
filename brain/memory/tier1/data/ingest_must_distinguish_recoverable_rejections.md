---
id: ingest_must_distinguish_recoverable_rejections
title: "An ingest path with no recoverable rejection destroys data and reports success"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-02
tags: [ingest, validation, data-loss, contracts]
supersedes: []
source_ids: [an_ingest_boundary_with_no_concept_of_a_recoverable_rejection_destroys_data_for_, qanas_knowledge_graph_block_accepted_not_stored, extra_allow_proves_a_field_arrives_never_that_it_is_stored_find_the_mapper_not_t]
---

## Claim
A boundary that accepts data must be able to say "rejected, and here is why, and it can be re-sent". If every failure path either discards the payload or is caught and reported as success, data loss is unbounded and invisible. Acceptance by a validator is not storage: find the code that writes rows.

## Why
Ingest errors come from an open-ended set of causes - schema drift, type mismatch, a missing column, a size limit. If the boundary has only two outcomes, stored and "fine", then every one of those causes maps to silent loss, and the sender has no signal to retry on. Permissive validation makes it worse by accepting unknown fields that no mapper ever persists.

## Apply when
- Designing or reviewing an endpoint that receives data from another service
- Records are missing while the sending side reports success
- Adding fields to a payload and assuming they are stored
- A validation layer is configured to allow unknown fields

## Evidence
Measured: three independent ways to reject a valid submission were found at one ingest boundary, each destroying the submitted records and each still reporting the operation successful - a missing column named in a fixed insert statement, a type mismatch in the contract, and a size limit. In the same system a whole accepted block was dropped after validation because no mapper wrote it, and the sender was told twice that the fields were being stored.
