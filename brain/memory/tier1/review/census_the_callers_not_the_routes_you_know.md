---
id: census_the_callers_not_the_routes_you_know
title: "Census the callers of the storage function before claiming a rule is enforced"
kind: memory
tier: 1
topic: review
status: active
measured_on: 2026-10-09
tags: [invariants, auditing, census, enforcement]
supersedes: []
source_ids: [count_the_writers_before_you_claim_a_rule_is_enforced_grep_the_storage_call_not_, guard_the_callers_of_the_storage_function_not_the_agreement_between_the_writers_, a_count_of_callers_obtained_by_reading_is_a_hypothesis_only_a_guard_parametrised, a_guard_parameter_no_caller_can_supply_is_a_permanent_refusal_grep_for_the_keywo]
---

## Claim
An invariant enforced in the handler you know about is not enforced. Find the function that actually writes the state, enumerate its callers, and guard there - or add a test parametrized over every caller that fails when a new one appears. A count of callers obtained by reading is a hypothesis; a parametrized guard is a measurement.

## Why
Routes accrete. The incident you are fixing often arrives through a different writer from the one you are looking at, and a third writer gets added next month by someone who never saw the rule. Guards that check whether the writers you know about agree with each other are blind to a writer that asks nothing at all, because agreement is their success condition.

## Apply when
- Adding a validation rule or invariant to an existing write path
- Claiming that a condition cannot occur in the data
- Writing a consistency test between two known producers
- Before reporting how many places call a function

## Evidence
Measured: an invariant was enforced on the obvious triage endpoint; the incident it was written for had come through a different writer. Two divergence guards were then added, both asking whether the known writers agreed - and a third writer was found later that bypassed both. The durable form was a test parametrized over every caller of the storage function, with the caller count stated, so a new caller turns the suite red. In a separate audit, a grep-based count of three call sites was wrong until a parametrized guard over every file was run.

## Anti-pattern
Counting call sites by reading code and publishing the number as a fact.
