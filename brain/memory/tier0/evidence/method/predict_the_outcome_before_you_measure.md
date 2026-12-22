---
id: predict_the_outcome_before_you_measure
title: Write down what each outcome would mean before you take the reading
kind: memory
tier: 0
topic: evidence/method
status: active
measured_on: 2026-10-12
tags: [method, prediction, measurement, bias]
supersedes: []
source_ids: [a_count_cannot_attribute_only_a_row_can, a_regression_receipt_is_a_statement_about_a_base_and_the_base_moves_predict_befo, a_route_that_was_fast_because_it_was_doing_nothing_widening_an_empty_filter_is_a, name_the_outcome_that_would_be_a_warning_before_you_measure_not_after, pass_condition_as_transition_and_revert_file_before_config_experiment, verify_a_merge_in_the_merged_tree_parents_count_numstat_and_a_token_census_you_p]
---

## Claim
Before running the decisive measurement, record the outcomes you expect and what each would mean, including which result should be read as a warning. State pass conditions as transitions you will observe, not as states you hope to see. Then compare the result with the prediction instead of explaining the result.

## Why
After a number arrives, any outcome can be narrated as success, because the reasoning is done by someone who already knows which way it came out. A pre-recorded warning condition removes that freedom: the reviewer has to enumerate the surprise instead of celebrating it. Predicting also forces you to state the base and the units in advance, which is where most comparison errors live.

## Apply when
- running the measurement that will decide whether to ship
- an experiment where one direction would be inconvenient
- the person interpreting the result is the person who hoped for it
- defining a pass condition for an experiment or a configuration change
- verifying that a merge or migration did what you intended

## Evidence
Before a live re-measure, an agent recorded three possible outcomes, including 'a count above the predicted 12 is a warning, not a win, and I want the extras listed'. It came back 16. Because the warning had been written first, the reviewer enumerated the extra cases and found they shared one shape, instead of reading the higher number as improvement.

## Anti-pattern
Deciding after the fact which direction counts as good news.
