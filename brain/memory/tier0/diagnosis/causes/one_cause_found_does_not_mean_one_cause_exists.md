---
id: one_cause_found_does_not_mean_one_cause_exists
title: A guard can be wrong in several independent ways at once
kind: memory
tier: 0
topic: diagnosis/causes
status: active
measured_on: 2026-10-07
tags: [diagnosis, root-cause, layers, verification]
supersedes: []
source_ids: [a_guard_can_be_wrong_in_three_independent_ways_at_once_fixing_the_top_layer_expo]
---

## Claim
After finding a cause, keep testing: fixing the outermost fault often exposes another beneath it. Verify that the component now works end to end, not that the specific defect you named is gone. State how many independent faults you found and which ones you proved.

## Why
Independent faults in one component mask each other: while the outer one dominates, the inner ones are never exercised, so no evidence of them exists until the outer one is removed. This makes 'the root cause' a misleading phrase at the moment of diagnosis — what you have found is the first cause the system allowed you to see.

## Apply when
- a fix is ready and the symptom is expected to disappear
- a component has never once been observed working correctly
- a check compares values the system may never produce
- the first cause explains the symptom but was easy to find
- verifying a repair of something that was silently broken

## Evidence
A terminal-state guard on a live event stream had three independent defects stacked: another component's sentinel was doing the work the guard appeared to do; the guard's allowed values were names the database never writes, so its authoritative branch had never fired; and its lookup used the wrong key. Each was only visible after the one above it was removed.
