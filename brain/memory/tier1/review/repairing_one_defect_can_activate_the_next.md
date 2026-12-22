---
id: repairing_one_defect_can_activate_the_next
title: "Repairing one line can activate the latent defect below it"
kind: memory
tier: 1
topic: review
status: active
measured_on: 2026-10-02
tags: [defects, ordering, regression, risk]
supersedes: []
source_ids: [check_fix_order_repairing_a_broken_line_can_activate_the_latent_defect_below_it, a_guard_can_be_wrong_in_three_independent_ways_at_once_fixing_the_top_layer_expo, a_fail_louder_fix_can_be_punished_by_a_strict_equality_consumer_downstream]
---

## Claim
In a chain where an upstream step swallows failures, fixing that step exposes downstream code that has never run with a real failure value. Decide the fix order deliberately, and check what the newly reachable path does - including consumers that compare values strictly.

## Why
Silent-failure code protects everything downstream from ever seeing the failure case. The downstream handling is therefore untested by production, and often wrong. Making an error louder is a behaviour change for every consumer: one that previously never received the error may now reject, retry, or crash on it.

## Apply when
- Fixing a swallowed exception or a silent fallback
- A guard has several stacked problems and you fixed the outermost
- Making a component report failures that it previously hid
- Planning the sequence of a multi-part fix

## Evidence
Measured: a reported chain had an exception caught at one layer, the result discarded at the next, and a status written as complete at the third; repairing only the first would have exposed the second. Separately a guard over a stream had three independent defects stacked, so each fix revealed the next, and a fail-louder change was punished by a downstream consumer that compared the value for strict equality.
