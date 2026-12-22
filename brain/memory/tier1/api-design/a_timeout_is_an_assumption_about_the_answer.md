---
id: a_timeout_is_an_assumption_about_the_answer
title: "A timeout is an assumption about the answer, not a property of the route"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-06
tags: [timeouts, clients, diagnosis, copying]
supersedes: []
source_ids: [a_timeout_is_an_assumption_about_the_answer_not_a_property_of_the_route_and_extr, a_timeout_is_an_assumption_about_the_answer_s_size_and_copying_someone_else_s_ca, fixed_client_timeout_on_size_dependent_work_is_a_silent_size_limit, a_timed_out_post_is_a_failed_reading_of_a_write_that_may_have_succeeded_recover_]
---

## Claim
A client timeout encodes a guess about how long a correct response takes, and that guess scales with the size of the answer. Before declaring an endpoint broken, retry once with a much larger bound. Never copy another reader's timeout without re-deriving it, and never treat a timeout as evidence that the work did not happen.

## Why
The client observes only its own deadline. Nothing in a timeout distinguishes "the server never answered" from "the answer was larger than I waited for", and a copied cap propagates one person's assumption to everyone, so repeated independent failures look like corroboration. For writes the asymmetry is worse: the request may have been fully applied before the client gave up.

## Apply when
- Several readers independently report an endpoint as hanging
- A call fails only on large inputs or for certain tenants
- Choosing a client timeout, or copying one from existing code
- A write request times out and you are considering a retry

## Evidence
Measured: an endpoint was reported as "hangs, never answers anybody" after seven attempts by three readers using three HTTP clients and three credential types, with caps between 20 and 60 seconds. It answered: 200 with 4584 bytes in 67.0 s. Every cap was below the answer, and each new reader had copied the previous one. Separately a POST timed out while the row had in fact been created; recovery was to list and find the created row, because a blind second POST would have created a duplicate.

## Anti-pattern
Boarding "the route hangs" as a finding after several readers used the same cap.
