---
id: address_work_by_raw_identifier
title: Address shared work by raw identifier, never by a rendered or shortened label
kind: memory
tier: 0
topic: delegation/coordination
status: active
measured_on: 2026-10-09
tags: [coordination, identifiers, communication, ambiguity]
supersedes: []
source_ids: [corroboration_only_counts_on_the_part_both_parties_measured_the_rest_is_inherite, corroboration_requires_a_blind_second_reading_you_cannot_corroborate_a_number_on, in_dense_cross_traffic_the_field_that_degrades_first_is_who_not_what_and_a_mis_r, qanas_rule_provenance_not_engine_names_20261012, when_two_workers_results_support_each_other_exchange_raw_identifiers_not_conclus]
---

## Claim
When handing work to someone else, name the object with the exact string the tools accept: full path, full revision, full identifier, full name. Do not use a display form, a prefix, a truncation, an ordinal such as 'the third one', or a label the other side must map back. State which naming scheme you are using when more than one exists.

## Why
A rendered label is produced by the sender's view and consumed by the receiver's, and the two views can differ without either party noticing, so the receiver acts confidently on the wrong object. Ordinals are worse: they depend on a sort order that is rarely stated and often changes. The cost of the raw form is a few characters; the cost of a mis-resolved reference is work done against the wrong target.

## Apply when
- delegating a task that names files, records or revisions
- a value has a short form and a long form
- referring to an item by its position in a list
- two naming schemes exist for the same objects
- a receiver will paste your reference into a tool

## Evidence
Human-readable titles and short labels repeatedly resolved to the wrong object between agents, while full identifiers never did. One instance: a worker used an ordinal to refer to an item in a list the receiver had sorted differently, and the receiver edited the wrong record.

## Anti-pattern
Writing 'the latest one' or a truncated id into a hand-off.
