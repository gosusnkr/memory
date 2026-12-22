---
id: delete_the_duplicate_do_not_synchronise_it
title: "When a second implementation appears, delete one; do not build machinery to keep them in step"
kind: memory
tier: 1
topic: review
status: active
measured_on: 2026-10-08
tags: [duplication, refactoring, maintenance, single-source]
supersedes: []
source_ids: [qanas_second_implementation_of_a_value_that_already_has_one, when_main_moves_under_you_rebase_delete_your_duplicate_mechanism_and_re_measure_, a_one_file_structural_guard_proves_one_file_widen_the_anti_duplication_test_to_t]
---

## Claim
Two implementations of one value will diverge, and a comment or a test asserting that they are kept in step is not a mechanism. Choose an owner, delete the other, and if a merge brings in someone else's equivalent fix, delete yours rather than keeping both.

## Why
Synchronisation machinery adds a third thing to maintain and still only detects divergence after it happens. It also hides the design question - which component owns the value - behind an apparently cheap test. The duplicate usually wins in the surface nobody is testing, which is why the defect reaches users rather than the suite.

## Apply when
- A code review shows the same transformation in two places
- Main gains an overlapping fix while your branch is open
- Someone proposes a test that asserts two constants are equal
- A bug is fixed in one surface and reappears in another

## Evidence
Measured twice in one evening in one codebase: a computed structure was correct while a template re-derived the same value from a different key and printed a wrong one. In another case, main gained a merged fix overlapping the branch in flight; the resolution was to rebase, delete the branch's duplicate mechanism in favour of the merged one, and re-measure. A comment claiming two lists were "kept deliberately in step" was replaced with set equality asserted in both directions.
