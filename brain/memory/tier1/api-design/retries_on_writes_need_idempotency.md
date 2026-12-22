---
id: retries_on_writes_need_idempotency
title: "Prove idempotency at the receiver before adding a retry to a write"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-08
tags: [retries, idempotency, writes, reliability]
supersedes: []
source_ids: [before_adding_a_retry_to_a_write_prove_idempotency_at_the_receiver_and_name_the_, a_timed_out_post_is_a_failed_reading_of_a_write_that_may_have_succeeded_recover_]
---

## Claim
Before adding a retry to any state-changing call, check at the receiver what a repeat does: does it deduplicate, does it create a second record, which counters does it inflate? If it is not idempotent, make the recovery path a read that finds the record, or add an idempotency key - do not re-send.

## Why
A retry converts an ambiguous outcome into a duplicate. The client cannot tell a lost response from a lost request, so the "safe" retry is only safe if the receiver collapses repeats. Where it does not, the retry both corrupts the data and inflates the very metrics used to judge whether the retry helped.

## Apply when
- Adding resilience to a client that performs writes
- Reviewing a change that wraps a POST in a retry loop
- A write timed out and you need a recovery procedure
- Designing an endpoint that may be called twice

## Evidence
Measured: a bounded retry was ordered for a suppression write. The precondition was checked at the receiver before any code was written - what a duplicate request creates, and which counters it would inflate. In a related case a timed-out job creation had already succeeded; the correct recovery was to list jobs and use the existing row, and a blind retry would have produced two jobs and a misleading control.
