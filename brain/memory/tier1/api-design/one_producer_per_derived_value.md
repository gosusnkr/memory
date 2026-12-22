---
id: one_producer_per_derived_value
title: "One derived value, one producer: prove duplicate copies disagree by executing them"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-08
tags: [duplication, single-source, derivation, auditing]
supersedes: []
source_ids: [a_derived_value_computed_in_two_places_loses_silently_in_the_second_consumer, qanas_second_implementation_of_a_value_that_already_has_one, prove_a_duplicated_transformation_disagrees_by_executing_every_copy_on_one_split, a_one_file_structural_guard_proves_one_file_widen_the_anti_duplication_test_to_t]
---

## Claim
When the same value is computed in more than one place, the copies will diverge, and the loss is silent at whichever consumer uses the second copy. Make one function the owner, and prove the duplicates were wrong by running every copy over one input that splits them - not by reading the code.

## Why
Duplicate derivations start identical, so reviews see agreement and nothing enforces it. They diverge on inputs nobody thought about, and each copy returns a well-formed value, so no error surfaces - only two different answers in two different places. Executing all copies on a chosen input is the only form of evidence that names which inputs they disagree on.

## Apply when
- The same concept is computed in a route, a template, and an export
- Reviewing a change that adds a local re-derivation "for convenience"
- Declaring one function the single owner of a transformation
- Two surfaces show different values for the same record

## Evidence
Measured: a branded report printed "no code excerpt" for all 22 findings that did carry excerpts, because one route derived the excerpt from the stored column while the template re-derived it from a different key. An audit of one repository found six independent implementations of "which repository does this record belong to"; running all six over a single splitting input showed exactly where they disagreed, which code review had not. A structural guard that policed one file was widened to the whole tree and immediately found more copies.

## Anti-pattern
Adding a synchronisation test between two implementations instead of deleting one.
