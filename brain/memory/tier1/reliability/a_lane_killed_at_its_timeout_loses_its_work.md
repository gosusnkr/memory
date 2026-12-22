---
id: a_lane_killed_at_its_timeout_loses_its_work
title: "A stage killed at its timeout loses everything it had: publish a coverage receipt"
kind: memory
tier: 1
topic: reliability
status: active
measured_on: 2026-10-06
tags: [timeouts, coverage, partial-results, reporting]
supersedes: []
source_ids: [a_lane_killed_at_its_timeout_loses_every_finding_it_had_and_the_degraded_flag_th, a_success_path_that_never_checks_coverage_loses_work_silently_engineering_reliab, publish_a_coverage_receipt_for_a_sampling_engine_or_absence_and_a_negative_rende, executed_means_we_started_it_a_verdict_needs_it_finished_engineering_coverage_v1]
---

## Claim
Long-running stages should checkpoint partial results and publish what they covered. Without a receipt that names which parts ran to completion, a stage that was killed is indistinguishable from a stage that found nothing - and "executed" is not "finished".

## Why
A success path that never checks coverage treats absence as a clean result, because both produce an empty set. The consumer sees a complete-looking answer, often rendered as the value meaning healthy. Partial coverage is also the normal case for sampling or model-driven stages, so the receipt is the only way any comparison over time is meaningful.

## Apply when
- A stage can be killed by a timeout or a resource limit
- A pipeline reports completion while some work did not run
- Comparing results between two runs that may have differed in coverage
- Designing a report that distinguishes "nothing found" from "nothing looked"

## Evidence
Measured: a processing lane killed at its timeout lost every result it had already produced, and the flag recording the degradation named no stage, so no consumer could tell which part was missing. In a related system a stage that was started but never finished still counted as executed, so a completeness indicator read healthy, and comparisons between runs reported items as resolved when they had merely not been examined.
