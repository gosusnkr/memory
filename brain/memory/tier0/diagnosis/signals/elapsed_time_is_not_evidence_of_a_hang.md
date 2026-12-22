---
id: elapsed_time_is_not_evidence_of_a_hang
title: Elapsed time is not evidence of a hang
kind: memory
tier: 0
topic: diagnosis/signals
status: active
measured_on: 2026-10-09
tags: [diagnosis, timeouts, progress, shared-systems]
supersedes: []
source_ids: [a_fast_minute_is_not_a_quiet_box_never_close_a_latency_item_on_one_sampling_phas, diagnose_a_wedged_python_process_with_py_spy_before_killing_it_resolve_frames_ag, elapsed_time_is_not_evidence_of_a_hang_check_progress_before_diagnosing_a_stuck_]
---

## Claim
Before calling a job stuck, read its output for progress and compare against what it is actually doing. Duration alone is a property of the workload and the machine, not a symptom. On a shared machine, contention makes everything slower for everyone, so long is the expected state.

## Why
A hang and slow progress produce the same observation from outside: nothing new has been reported recently. Progress output discriminates between them in seconds, and killing a job destroys both the work and the evidence that would have shown which it was. Inspecting a live process's stack is also usually available before termination.

## Apply when
- about to kill or restart a long-running job
- a child or colleague's task has run longer than you expected
- several heavy jobs share one machine
- a timeout fired and is being reported as a failure of the subject
- declaring a latency problem from one sampling window
- A job, test run, or request has been running longer than you expected
- Several heavy workloads are sharing one machine
- Before escalating "it is stuck" to anyone else

## Evidence
An agent saw a child's two test runs at one hour elapsed and told it they were hung and should be killed. They were at about 55% of a 45-minute suite on a machine running four such suites at once. The child replied that nothing had hung; it had simply ended its turn instead of polling.

Also measured, in engineering practice: Measured: two test runs at one hour elapsed were declared hung and ordered killed; they were at roughly 55% of a 45-minute suite on a machine where four other full-suite runs were in flight. Separately, three processes wedged for about 71 hours at zero CPU were diagnosed without stopping them by dumping their stacks with a sampling profiler, which named the blocking frame in seconds.

## Anti-pattern
Using duration as the symptom and a kill as the diagnostic.
