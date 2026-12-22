---
id: regression_proof_is_three_numbers
title: "Prove \"no new failures\" with three numbers from paired runs, not with a failure count"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-08
tags: [testing, regression, evidence, ci]
supersedes: []
source_ids: [regression_proof_is_three_numbers_collected_delta_cheap_first_then_failure_id_in, regression_evidence_contract_collected_delta_passed_delta_failure_set_intersecti, compare_two_full_suite_arms_as_sets_of_ids_from_junitxml_and_say_so_when_the_quo, prove_no_new_failures_by_set_subset_against_a_pristine_baseline_clone_not_by_a_f, two_equal_test_failure_counts_are_not_the_same_failures_diff_the_name_sets_both_, a_regression_receipt_is_a_statement_about_a_base_and_the_base_moves_predict_befo]
---

## Claim
Compare a change against its base with: (1) the collected-test delta, taken cheaply before the runs; (2) the passed delta; (3) the failure-id sets, intersected and diffed in both directions. Equal failure counts do not mean the same failures. Predict the collected delta before you run, and re-state the prediction if the base moves.

## Why
A count is a lossy projection of a set. Two arms can lose and gain different tests and net to the same number, and two arms that both died early intersect perfectly. The collected delta is the cheap guard: if it does not equal the number of tests you added, the comparison is already invalid, and you learn that in seconds instead of after an hour-long run. Set arithmetic is the only form that names which tests changed state.

## Apply when
- Claiming a change introduces no regressions
- Comparing a branch against main or against a baseline someone else published
- Before a long suite run, to decide whether it is worth starting
- When your failure count matches the published baseline exactly

## Evidence
Measured across six workers in one estate: a failure-set intersection alone was accepted as proof until two arms that had both collapsed early intersected perfectly. The adopted contract was collected delta first (seconds), then a paired run with JUnit XML, then set comparison of failing ids both ways. In one paired run base and head both reported 168 failures and 19 errors while the id sets differed by three, netting to zero. Predictions of the collected delta were recorded before the run and checked afterwards.

## Anti-pattern
Publishing "same number of failures as base, so no regression".
