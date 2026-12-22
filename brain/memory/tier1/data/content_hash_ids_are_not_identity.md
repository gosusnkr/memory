---
id: content_hash_ids_are_not_identity
title: "A content hash is not an identity: name every input and keep an alias table"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-07
tags: [identity, hashing, keys, migrations]
supersedes: []
source_ids: [a_content_hash_fingerprint_is_not_an_identity_the_same_id_can_name_another_team_, an_id_that_is_content_anchored_can_still_be_location_dependent_the_line_number_s, a_key_change_renames_every_row_once_so_the_alias_table_is_the_precondition_not_t, reconstruct_the_hash_to_learn_the_basis_the_field_the_api_shows_is_not_always_th]
---

## Claim
Before treating a hash as an identifier, enumerate exactly which fields it covers. Fields that are missing make the identifier collide across unrelated contexts; fields such as line numbers that move with unrelated edits make it unstable. Any change to the inputs renames every existing record at once, so the first deliverable of a re-keying project is the old-to-new alias table.

## Why
A hash is only as specific as its inputs, and nothing in the value says what they were. Omitting a scoping field produces silent cross-context collisions; including a volatile field produces churn that destroys all human decisions attached to the identifier. Changing the inputs is itself a rename event delivered at 100% rate - the exact failure the change is meant to fix.

## Apply when
- Designing an identifier derived from record content
- Human decisions, comments, or suppressions are attached to a derived id
- Identifiers change when unrelated edits happen nearby
- Planning to add or remove a field from an existing fingerprint

## Evidence
Measured: an identifier was the first eight hex characters of a fingerprint that hashed the advisory and package but not the repository, so the same identifier named findings in different teams' repositories. In the same system the hash included the text of a line selected by its number, so an unrelated edit above it produced a new identifier and the stored human decisions no longer matched. A re-keying plan renamed all 27,141 identifiers in one event, which made the alias table the precondition rather than the cleanup.
