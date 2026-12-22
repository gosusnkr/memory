---
id: a_test_that_cannot_import_cannot_fail
title: "A test that cannot import or cannot reach its subject is not a test"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-09
tags: [testing, imports, environment, vacuous-tests]
supersedes: []
source_ids: [a_test_that_cannot_import_cannot_fail, pytest_collect_only_exit_0_does_not_mean_no_test_is_missing_a_function_local_imp, a_fixture_fake_that_stops_applying_guards_nothing, patch_the_external_seam_not_the_symbols_your_fix_adds_or_your_red_at_base_is_an_, before_writing_tests_in_an_existing_module_check_whether_that_module_s_auth_help]
---

## Claim
Collection errors, function-local import errors, and fixtures whose patch target no longer exists all produce results that look like ordinary failures or ordinary passes, never "this test never ran". Before comparing suite results, confirm which interpreter and which installed packages produced them, and check that each test reached its own subject.

## Why
Pytest reports an unimportable module as a collection error and an unimportable function-local dependency as a normal failure, so there is nothing distinctive to grep for. A monkeypatch whose target moved stops applying silently: the test then exercises the real path, fails on an unrelated error such as "no credential", and the failure is attributed to the feature rather than to the harness. In each case the suite's verdict is about the environment, not about the code.

## Apply when
- Two runs at the same commit report different failure counts
- Before publishing a baseline or a before/after comparison
- After moving, renaming, or wrapping the seam a fixture patches
- When a test fails with an error unrelated to its assertion

## Evidence
Measured: two full-suite arms at the same commit gave 185 and 186 failures and a three-id set difference. Nothing was flaky - each id failed 100% of the time on one interpreter and passed 100% on the other, because the two interpreters on the machine carried different packages. Separately, `--collect-only` exited 0 with zero collection errors while four tests still could not reach their assertions: every lost import was inside the test body, so the tests were collected, run, and filed as ordinary failures. They were found by parsing the JUnit XML for "No module named".

## Anti-pattern
Quoting a failure count without naming the interpreter, the package set, and the directory layout that produced it.
