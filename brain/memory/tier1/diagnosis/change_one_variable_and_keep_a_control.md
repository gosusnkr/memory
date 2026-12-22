---
id: change_one_variable_and_keep_a_control
title: "Change one variable, and look inside the data you already have for a control"
kind: memory
tier: 1
topic: diagnosis
status: active
measured_on: 2026-10-05
tags: [experiments, controls, root-cause, measurement]
supersedes: []
source_ids: [same_engine_control_inside_one_data_set_kills_three_root_cause_candidates_withou, send_the_query_that_can_falsify_your_own_hypothesis_with_a_control, qanas_pool8_hypothesis_refuted_by_moving_the_variable, make_the_environment_identical_in_both_arms_then_say_what_you_changed_about_it, a_rule_learned_from_one_failing_case_and_one_passing_case_fixes_the_variable_tha]
---

## Claim
Form the hypothesis, then find the one query or one changed field that can refute it, and run it next to a control that should not move. Existing data often already contains the control - two records that differ only in the suspected variable - which rules out causes without a new run.

## Why
A correlation over a population is consistent with many causes, and every one of them explains the observed data equally well. Moving exactly one field, or comparing two cases that share everything except the suspected one, cuts the candidate set directly. A rule learned from one failing case and one passing case fixes the variable that differed, which is not necessarily the one that mattered - unless you held the others constant.

## Apply when
- A hypothesis fits every observation you have
- Two configurations differ in several ways and one of them works
- Before requesting an expensive run or a destructive experiment
- An apparently perfect correlation across a population

## Evidence
Measured: a queue setting correlated perfectly with a class of stuck builds; moving one field on a single definition refuted it immediately. In another case two runs of the same source at the same commit produced different identifiers, and a same-engine comparison inside the existing data set eliminated three root-cause candidates without any new run. A third case replaced an argument about which of two stages dropped a value by reading the history that showed when each was introduced.
