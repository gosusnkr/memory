---
id: few_runs_are_not_evidence_of_a_fix
title: A difference seen in a few runs can vanish when you double them
kind: memory
tier: 0
topic: evidence/measurement
status: active
measured_on: 2026-10-07
tags: [measurement, sampling, variance, experiments]
supersedes: []
source_ids: [a_distinct_run_is_not_independent_evidence_measure_the_content_the_model_actuall, an_a_b_at_n_4_that_looks_like_a_fix_can_vanish_at_n_8_double_the_runs_before_you]
---

## Claim
When comparing two configurations of a noisy process, repeat until the baseline arm's own variance is visible, then double the runs before shipping the claim. Check whether the same cases are unstable in both arms, not only the totals. Repeating a run over identical input is not independent evidence when the thing being measured reads the same content each time.

## Why
With few repetitions the two arms' noise bands overlap completely, so an apparent effect is only which draws landed where, and the first result is the one most likely to be reported. Looking at which specific cases moved, rather than at the aggregate, shows directly whether instability changed or merely moved around.

## Apply when
- comparing two configurations of a model, scheduler or flaky system
- a small experiment appears to confirm a convenient fix
- about to report a variance or determinism figure
- the effect size is close to noise you have already seen
- a conclusion rests on repeated runs over identical input

## Evidence
An experiment asked whether a sampling parameter caused verdict churn. At four runs per arm the instability fell from 4 of 12 cases to 1 of 12, which read as a fix. At eight runs per arm the arms matched and the same three cases were unstable in both: the effect was an artefact of too few runs.
