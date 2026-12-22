---
id: "a_base_moves_so_re_measure_it"
title: "A base is not a constant: re-measure it, do not predict it"
kind: memory
tier: 0
topic: "evidence/comparison"
status: active
measured_on: 2026-10-09
tags: [baselines, comparison, regression, measurement]
supersedes: []
source_ids: [a_base_that_moved_is_a_different_experiment, a_baseline_failure_count_is_meaningless_until_the_interpreter_is_named, a_regression_receipt_is_a_statement_about_a_base_and_the_base_moves_predict_befo, a_stored_base_is_not_a_constant_schedule_last_to_merge_last, re_read_origin_main_immediately_before_merging_a_prepared_red_on_parent_proven_f, when_main_moves_under_you_rebase_delete_your_duplicate_mechanism_and_re_measure_]
---

## Claim
A before/after comparison is a statement about one base, and the base moves while you work. Re-read the base immediately before you act on the comparison, and if it moved, re-measure instead of arguing that the changes do not overlap. Name the base revision, the method and the environment beside every baseline number.

## Why
Overlap reasoning answers 'did the two changes touch the same files', which is not the question; behaviour couples through shared state, imports, fixtures and ordering, so a clean merge is not evidence of an unchanged result. A baseline count also depends on the environment that produced it, so quoting someone else's number without their interpreter, layout and revision compares two different experiments. Re-reading the base before acting is cheap, and sometimes shows the work is already done.

## Apply when
- reporting 'no new failures' or a performance delta
- the shared mainline moved while your run was in flight
- quoting a baseline number somebody else measured
- preparing a change whose premise was measured hours ago
- scheduling several changes that will land in sequence

## Evidence
A branch was measured against one base; the mainline then moved to a commit touching entirely different files, and 'almost certainly carries' was treated as a result. It was not a measurement; the correct action was to let the in-flight run finish as a valid comparison against the base actually used, then re-intersect against the new one. In other sessions a quoted baseline failure count failed to reproduce until the interpreter and layout were named.

## Anti-pattern
Arguing from zero file overlap instead of re-running against the new base.
