---
id: prove_a_new_test_is_red_at_base
title: "Prove a new test is red at base, behaviourally, in a separate checkout"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-08
tags: [testing, red-at-base, worktree, evidence]
supersedes: []
source_ids: [measure_the_base_suite_in_a_separate_worktree_and_prove_red_at_base_behaviourall, patch_the_external_seam_not_the_symbols_your_fix_adds_or_your_red_at_base_is_an_, a_negative_test_is_green_at_base_when_the_page_renders_nothing_anchor_it_to_the_, red_at_base_for_ui_tests_the_fixture_must_not_contain_the_string_you_assert_and_, measure_red_on_parent_in_a_git_worktree_at_the_parent_sha_not_a_stash_once_your_, a_control_that_errors_is_not_a_control_red_on_parent_can_be_red_for_the_wrong_re]
---

## Claim
A test added with a fix must be shown failing on the unchanged base for the reason it names. Run that check in a separate detached checkout of the base, never in the tree you are editing. An import error, a build error, or an empty page is not a valid red: patch an external seam that exists in both trees, and anchor negative assertions to the thing they deny.

## Why
Red-at-base is the only evidence that the test can detect the defect at all. If the test errors at base because your new symbol is missing, you have proved the new code is absent, not that the old code was wrong. If the page renders nothing at base, a negative assertion ("no such element") is satisfied by emptiness, so it would also pass over a broken fix. And a base measured inside a tree you are editing is not a base at all - a mid-run edit silently poisons the run.

## Apply when
- Shipping a bug fix together with its regression test
- A new test passes unchanged on the base commit
- Writing a negative assertion for a UI or rendered output
- Measuring a baseline while continuing to work in the same directory

## Evidence
Measured: a base full-suite run was started inside the tree that was then edited; a missing import introduced mid-run failed every test that touched that module, and the run still reported a complete failure list. The fix was to create a second detached checkout at the base commit. In another case the fixture patched the function the fix had just introduced, so at base eight tests errored because the fixture could not build. In a UI change, 2 of 13 new tests were green at base: both were negative assertions satisfied by a loading skeleton, and one positive assertion was satisfied by the fixture's own title text instead of the new cell.

## Anti-pattern
Accepting "the test passes with the fix" as proof that the test guards the fix.
