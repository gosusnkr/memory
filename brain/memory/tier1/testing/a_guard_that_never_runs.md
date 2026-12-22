---
id: a_guard_that_never_runs
title: "Check where a guard runs, not whether it exists"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-09
tags: [testing, ci, guards, coverage]
supersedes: []
source_ids: [a_guard_that_skips_cleanly_when_its_precondition_is_absent_contributes_nothing_i, before_citing_any_test_suite_as_a_safety_net_grep_the_pipeline_yaml_for_the_test, a_test_wrapper_needs_a_negative_control_and_a_loud_skip_or_it_is_the_silence_it_, read_the_junit_xml_for_skipped_not_the_summary_line_a_wrapper_that_silently_skip, qanas_zero_ci_test_invocations_21_definitions]
---

## Claim
Before citing a test or a check as a safety net, find the pipeline step that executes it and confirm it does not skip itself. Guards that skip cleanly when a precondition is missing, wrappers that swallow their own skips, and suites with no runner in CI all produce silence that reads as health.

## Why
A skip is an unverified claim that rots. It is recorded as "not failed", aggregated into a green run, and never surfaces the fact that the check's precondition disappeared months ago. A suite that no pipeline invokes is a document, not a control: it imposes no cost when it breaks, so it drifts until it cannot even run.

## Apply when
- Citing a suite or guard as the reason a risk is covered
- A check depends on a sibling repository, a service, or an environment variable being present
- Adopting a wrapper that runs another runner
- Before relying on a repository's tests during an incident review

## Evidence
Measured: a cross-repository parity guard parametrized over shared files skipped every case when the sibling repository was not checked out next to it, and that was the normal layout in the environment where it ran. Reading the pipeline definitions in the same estate showed zero test invocations across all 21 pipeline definitions - none of the suites cited as coverage ran in CI at all. A separate wrapper that drove another language's runner reported success while silently skipping; it was found by reading the skipped entries in the XML, not the summary line.

## Anti-pattern
Reading a skip count as zero risk.
