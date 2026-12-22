---
id: read_test_results_from_machine_receipts
title: "Read suite results from a machine receipt, never from a terminal tail"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-07
tags: [testing, tooling, evidence, ci]
supersedes: []
source_ids: [whole_suite_timeout_kills_pytest_before_summary_grep_failed_is_vacuous, a_missing_pytest_summary_line_can_be_your_own_doubled_q_measure_the_tool_before_, pytest_addopts_q_plus_an_explicit_q_silences_the_summary_junitxml_is_the_only_re, pytest_q_when_addopts_already_has_q_is_qq_and_qq_deletes_the_summary_count_line, tb_no_keeps_the_failure_message_in_the_junit_xml_read_the_message_field_before_t, never_diff_two_runs_through_a_truncating_pipe]
---

## Claim
Capture results with a structured report (JUnit XML or equivalent) and compare those files. Terminal output can be truncated by a pipe, silenced by duplicated quiet flags, or cut off entirely when an outer timeout kills the run before the summary prints - and every one of those failures looks like a clean result.

## Why
Human-readable output is produced last and discarded first. A pipe through `tail` drops the exact lines you need, a repository-level `-q` plus your own `-q` removes the summary line, and a killed process never prints one. Searching that output for failure markers then returns nothing, which reads as success. The structured report is written per test as the run proceeds, so it survives truncation and it carries the failure message even when tracebacks are suppressed.

## Apply when
- Running a long suite and reporting the result
- Comparing two runs, or any before/after measurement
- The summary line is missing from your captured output
- A run was wrapped in an external timeout or run in the background

## Evidence
Measured: a suite was run on a branch and on a clean copy of main as `timeout 3000 pytest -q | grep -E '^(FAILED|ERROR)'`, both produced zero lines, and both were reported clean. In fact the suite hung and both runs were killed at exactly 3000 s, about halfway, before any summary was printed. In the same estate a worker reported the suite as order-sensitive after piping output through `tail -15`, and another lost the summary count because the project configuration already set a quiet flag and an explicit one doubled it.

## Anti-pattern
Deriving a pass from the absence of failure lines in captured stdout.
