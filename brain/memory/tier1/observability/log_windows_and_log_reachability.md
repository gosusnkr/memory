---
id: log_windows_and_log_reachability
title: "A log is an instrument: prove it is reachable and measure its window"
kind: memory
tier: 1
topic: observability
status: active
measured_on: 2026-10-09
tags: [logging, evidence, diagnosis, absence]
supersedes: []
source_ids: [when_a_log_is_the_only_instrument_measure_its_window_before_trusting_it_tail_60_, qanas_diag_logs_tails_console_host_only, qanas_ado_poller_propagate_false_zero_diag_lines]
---

## Claim
Before using a log as evidence, confirm two things: that the reader can see the right source at all, and how much history the view covers. Zero matching lines means nothing until you have shown that a known event is visible through the same path.

## Why
Log views are filtered twice: by what the process sends to the collector and by what the reader asks for. A library configured not to propagate its records, a collector attached to one host of several, or a tail of the last N lines each produce an empty result that is indistinguishable from "the event did not happen". The absence is read as a measurement because the query ran successfully.

## Apply when
- Using log output to prove an event did or did not occur
- A diagnostic endpoint or aggregator returns zero lines
- The component you care about runs on a different host from the one you are reading
- Verification of a deployment depends on a single expected line

## Evidence
Measured before a deployment whose verification depended on one warning line: the log was checked first for readability by an independent route, then for its window. Both mattered. In the same estate an endpoint that tailed logs only covered one host, so zero lines for a component running elsewhere was not evidence; and a poller configured not to propagate its records was invisible to the aggregator entirely.

## Anti-pattern
Treating `tail -N` as an observation of a period rather than of N lines.
