---
id: send_the_query_that_can_falsify_you
title: Run the query that could falsify your own hypothesis, with a control
kind: memory
tier: 0
topic: diagnosis/method
status: active
measured_on: 2026-10-05
tags: [diagnosis, controls, hypothesis, method]
supersedes: []
source_ids: [a_rule_learned_from_one_failing_case_and_one_passing_case_fixes_the_variable_tha, a_same_cell_control_is_only_a_control_if_it_shares_the_target_s_connection, a_variable_you_never_changed_is_a_constant_of_your_method_not_of_the_system, an_undetectable_confound_survives_the_explanation_of_itself, same_engine_control_inside_one_data_set_kills_three_root_cause_candidates_withou, send_the_query_that_can_falsify_your_own_hypothesis_with_a_control]
---

## Claim
For each hypothesis, design the observation that would kill it and run that one. Pair it with a control that shares the conditions of the target, including the same connection, environment and population. A control taken through a different path is not a control.

## Why
Confirmatory evidence is compatible with several explanations, so collecting more of it changes nothing; the discriminating observation is usually cheap and settles the question in one step. Controls fail quietly when they differ from the target in some unexamined way, and the variable you never changed is a constant of your method rather than a property of the system, so it cannot appear in your conclusions.

## Apply when
- two explanations both fit the evidence so far
- about to collect more confirming data
- designing a control for a timing, access or data question
- a result depends on a setting you never varied
- a benign explanation is being accepted because it is plausible

## Evidence
Investigating why many records lacked an identifier, an agent handed up two queries: one to confirm the window hypothesis and one control that would kill the benign explanation if records from the same period did carry identifiers. The control settled it in a single pass instead of an argument about which component was at fault. In another case, a single failing and a single passing example led a team to fix the variable that differed while two independent errors were cancelling each other, and four readers used the right command for hours holding the wrong reason.

## Anti-pattern
Explaining the result you have instead of designing the result that would refute it.
