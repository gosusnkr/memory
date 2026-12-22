---
id: name_the_instrument_and_the_scope
title: A number is incomplete until you name the reader, the machine, the path and the filters
kind: memory
tier: 0
topic: evidence/reporting
status: active
measured_on: 2026-10-09
tags: [evidence, provenance, scope, reporting]
supersedes: []
source_ids: [a_filter_you_did_not_write_down_is_still_a_filter_an_unstated_scope_is_an_instru, a_reading_carries_the_time_it_was_taken_a_sha_carries_the_push_it_survived, an_undeclared_runtime_resolved_path_is_a_silent_input_to_every_number_taken_agai, in_a_multi_repo_product_does_not_exist_is_a_claim_about_a_working_directory, seventh_check_name_the_person_who_took_each_reading_in_the_same_sentence_as_the_, which_machine_before_what_number_name_the_host_and_path_in_the_same_sentence_as_]
---

## Claim
Publish every measurement with the things that select it: who took it, on which machine, in which directory, against which revision, with which filters and time range. An unstated filter is an instrument setting, not an implementation detail. 'It does not exist' and 'there are none' are claims about the place you looked.

## Why
Two people reading the same system through different unstated selectors produce different true numbers, and the disagreement looks like a factual dispute instead of a configuration difference. Nobody can reconcile the readings afterwards, because the settings that produced them were never recorded. The selector is also where the convincing wrong answer lives: a narrower scope returns a smaller number that is internally consistent and therefore passes every arithmetic check.

## Apply when
- publishing any count, duration or absence
- two readings of the same thing disagree
- a grep or query returns zero
- handing a measurement to someone who will act on it
- reusing a number somebody else published

## Evidence
A reported database state ('this column is missing, ingest returns 400') named the volume but not the host; it had been taken on a side machine last written months earlier, and a whole deployment queue was re-prioritised before anyone asked. Separately, four workers counted dated values in one file and got 3, 5, 6 and 7: every difference was a different unpublished regex, plus an assumed date range none of them had stated, and the widest pattern found a value fifteen months in the future that three readers had missed.

## Anti-pattern
Reporting a bare number and expecting the reader to assume your scope.
