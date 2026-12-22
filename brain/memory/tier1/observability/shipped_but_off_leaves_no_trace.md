---
id: shipped_but_off_leaves_no_trace
title: "A feature whose gate is never true leaves no trace: census its output"
kind: memory
tier: 1
topic: observability
status: active
measured_on: 2026-10-06
tags: [feature-flags, dead-code, census, configuration]
supersedes: []
source_ids: [shipped_but_off_count_the_output_because_a_never_true_gate_leaves_no_trace, shipped_but_off_a_feature_gated_on_a_flag_nobody_sets_leaves_no_trace_and_only_a, flag_gated_feature_is_indistinguishable_from_absent_feature, a_scope_filter_the_only_consumer_never_passes_is_a_scope_control_that_is_off]
---

## Claim
Code behind a condition that is never satisfied is indistinguishable from code that does not exist. Logs cannot find it, because it never logs. The only way to tell "shipped and working" from "shipped and never fired" is to count its output - rows written, events emitted, calls made - over a window where it should have fired many times.

## Why
Absence is silent. A guard that never fires, a flag nobody sets, and a filter whose only caller never passes it all produce exactly the same observable record as correct operation under the same conditions. Reading the source answers whether the branch exists, not whether it is reached, so the measurement has to be made on the output side.

## Apply when
- A feature was merged and deployed but nobody has reported it working
- Auditing a protective guard that has never fired
- A configuration flag was flipped and nothing changed
- Deciding whether code is dead before deleting it

## Evidence
Measured: two independent cases in one evening. A protective check ran on every deployment for months and never once fired, because the command it used to inspect the running state could not produce the output it parsed. A scope filter existed on a query, but its only caller never passed the parameter, so the control was permanently off. Both were found by counting output rows over a long window, not by reading logs.

## Anti-pattern
Concluding from a clean log that a feature is working.
