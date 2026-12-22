---
id: predict_the_collected_test_count
title: "Adding a source file can change the collected test count: enumerate the collectors that glob"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-09
tags: [testing, parametrize, baselines, prediction]
supersedes: []
source_ids: [a_collected_count_delta_is_not_the_tests_you_wrote_a_file_enumerating_parametriz, a_collected_delta_prediction_must_include_tests_that_glob_production_files_not_o, a_collected_count_prediction_must_cover_every_language_the_suite_globs_not_only_, a_collected_count_prediction_is_only_a_claim_if_you_enumerate_the_collectors_tha, adding_a_module_moves_collected_counts_because_conviction_suites_parametrize_ove, qanas_console_three_glob_driven_test_collectors]
---

## Claim
Before a paired suite run, predict the collected delta and include tests that parametrize over files rather than over cases you wrote. A suite can contain several independent glob-driven collectors, in more than one language, and each one adds a case for every new production file. If the actual delta differs from the prediction, stop and explain it before reading any failure numbers.

## Why
Parametrized census tests take the file tree as their input, so the unit of change is "a file exists", not "a test was written". Nobody who adds a module thinks of it as adding tests, so the collected delta looks wrong, gets explained away as noise, and destroys the only cheap check available on a long run.

## Apply when
- Adding a new module, script, or page to a repository that has census or parity tests
- Predicting the collected delta for a paired run
- A collected delta is larger than the number of tests you wrote
- The repository has test collectors for more than one language

## Evidence
Measured repeatedly in one repository: adding a single module under the application package raised the collected count by two, because two separate suites parametrized over the module tree. A later prediction missed because a third collector globbed production files in another language. The house rule became: list every collector that enumerates files, compute the per-file contribution of each, and itemise the predicted delta before the run.
