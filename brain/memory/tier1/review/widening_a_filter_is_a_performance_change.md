---
id: widening_a_filter_is_a_performance_change
title: "A correctness fix that widens a filter is a performance change"
kind: memory
tier: 1
topic: review
status: active
measured_on: 2026-10-09
tags: [performance, correctness, review, regression]
supersedes: []
source_ids: [a_correctness_fix_that_widens_a_filter_is_a_performance_change_0_rows_166_rows_i, a_route_that_was_fast_because_it_was_doing_nothing_widening_an_empty_filter_is_a, profile_before_you_optimise_two_calls_that_look_symmetrical_in_the_source_were_5]
---

## Claim
When a query, loop, or aggregate starts covering data it previously skipped, review it as a performance change: state the expected row counts before and after, and measure the endpoint. Code that was fast because it was doing nothing becomes slow in exactly the moment it starts being correct.

## Why
The diff of such a fix is small and reads as pure correctness, so nobody budgets for cost. The cost multiplier is the ratio of the new population to the old, which can be hundreds, and it is incurred on every call. Profiling after the fact finds the slow path but not the cause, because the slow code did not change - its input did.

## Apply when
- Fixing a filter, scope, or default that was excluding rows
- A system becomes slow with no obvious change to the slow code
- Enabling an aggregate over a population that was previously empty
- Reviewing a small diff that changes how much data is read

## Evidence
Measured: fixing an empty scope filter so operator aggregates computed over all 166 records instead of 0 turned a fast endpoint into an 86-second one, and on a single-worker service that blocked everything else. The cause was found by history archaeology rather than profiling, because the expensive code was unchanged. Profiling the fixed path then showed two calls that looked symmetrical in the source differing by 50 to 1.

## Anti-pattern
Treating a one-line scope fix as having no performance review.
