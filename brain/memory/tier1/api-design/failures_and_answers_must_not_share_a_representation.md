---
id: failures_and_answers_must_not_share_a_representation
title: "Never let a failure and a valid answer share one representation"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-08
tags: [contracts, error-handling, data-model, status]
supersedes: []
source_ids: [never_let_a_failure_and_an_answer_share_a_representation, one_status_token_for_we_failed_and_you_failed_is_a_representation_defect_check_a, unmeasured_quantity_must_render_as_typed_absence, an_error_converted_into_an_empty_result_is_a_shipped_defect_failure_becomes_indi]
---

## Claim
A status token, a null, a zero, or an empty list must not mean both "this is the measured result" and "we could not measure". Give failure its own value, and make the unmeasured case render as unmeasured - especially when the shared value is the one that reads as healthy.

## Why
Downstream consumers branch on the representation, not on the intent behind it. When the two meanings share a value, every consumer must guess, and each one guesses differently: one retries, one does not, one renders "fine". The reassuring reading always wins, because it is the one that stops people looking. Repairing it later is expensive because the stored history can no longer be separated.

## Apply when
- Choosing a status vocabulary or a sentinel value
- A retry path has to decide whether to re-ask
- An unmeasured quantity has to be rendered on a screen or in a report
- Reviewing a handler that converts an exception into an empty result

## Evidence
Measured twice in one day. A resolver stored "not found" both for a genuine negative answer and for a lookup that failed on a malformed identifier; since "not found" is an answer, the retry path never revisited 462 permanently wrong rows. A gate wrote the same failure status for "our dependency timed out" and "your code has confirmed critical findings", and each of four downstream surfaces degraded differently. In a third case an unmeasured uptime rendered as 0, which reads as "it restarted just now" - the opposite of "not measured".

## Anti-pattern
Catching an exception and returning an empty collection.
