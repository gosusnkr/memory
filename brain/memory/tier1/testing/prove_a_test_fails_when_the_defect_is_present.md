---
id: prove_a_test_fails_when_the_defect_is_present
title: "Prove a test fails when the defect is present, or it asserts nothing"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-05
tags: [testing, vacuous-tests, mutation, guards]
supersedes: []
source_ids: [a_test_can_specify_the_defect_sweep_for_vacuous_truth_pins, a_tolerant_assertion_set_makes_an_authorization_test_vacuous_prove_it_by_mutatio, an_or_fallback_is_safe_under_a_positive_assertion_and_silently_fatal_under_a_neg, or_empty_fallback_safe_positive_vacuous_negative, qanas_console_db_loop_summary_counts_swallows_operationalerror_and_returns_vacuo]
---

## Claim
A green test is evidence only if you have seen it red for the right reason. Before trusting any guard, mutate the code it guards (or the data it reads) and watch it fail. A test whose assertion set is tolerant (`status in (401, 403)`), whose haystack can be empty (`assert "X" not in (value or "")`), or whose subject raised before the assertion, passes without ever reaching the behaviour it names.

## Why
An assertion is a filter over outcomes. If the set of outcomes it accepts includes the broken one, the test cannot distinguish health from failure, and it still prints green - which is read as proof. Vacuous truth is worse than no test: it converts "nobody checked" into "we checked and it is fine", and it defends the defect in code review because deleting it looks like lowering coverage.

## Apply when
- Writing a test for a security gate, an invariant, or a bug you just fixed
- Reviewing a test whose assertion is a membership check over several status codes
- Reviewing a negative assertion (`not in`, `assert not`, `doesNotThrow`)
- A test passes on the first run, before you have ever seen it fail
- A suite is green but the defect is reported from production
- Inheriting a suite whose claims you have not personally seen fail

## Evidence
Measured while auditing a dashboard suite: two cards reported a perfect estate over an empty data set, and two existing tests pinned exactly that - one asserted "coverage == 100%" for an empty scope with the comment "nothing in scope, so vacuously covered". The bug was specified by the suite. In the same estate an authorization test asserted `status_code in (302, 401, 403)` and passed on a 401 that meant "no credential was presented", so it never reached the admin gate it claimed to guard. A third family used `assert "X" not in (field or "")`: when the field was dropped entirely the haystack became empty and the test passed, while the same expression under a positive assertion would have failed loudly.

## Anti-pattern
Counting a green test as coverage without ever having observed it fail.
