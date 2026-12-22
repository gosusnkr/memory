---
id: test_artifacts_carry_live_shaped_secrets
title: "Test runs and transcripts emit credential-shaped data into artefacts you archive"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-09
tags: [secrets, ci, artifacts, hygiene]
supersedes: []
source_ids: [qanas_console_artefacts_carry_suite_minted_jwt_in_log_and_xml, qanas_suite_logs_carry_test_jwt_secret_gate_exit2, qanas_secret_habit_tests_directory_shaped_20261013, pytest_truncation_protects_long_credentials_and_does_nothing_for_short_ones_a_su, a_paired_arm_receipt_needs_the_inode_not_the_entry_count_and_the_suite_prints_li]
---

## Claim
Treat suite logs, structured test reports, and agent transcripts as publishable artefacts: scan them before archiving, and expect credential-shaped tokens minted by fixtures. Truncation in a test runner protects long values and does nothing for short ones, so a surviving value does not mean the path is uncapped.

## Why
Test fixtures mint real-format credentials so the code under test accepts them, and failure output embeds request headers and payloads verbatim. The artefacts are then archived or attached to a build, which moves them across a publication boundary that nobody re-checks. Shape-based gates then fire on the artefacts, and the resulting alarm is often dismissed as expected noise - at which point real values pass too.

## Apply when
- Archiving suite logs or structured test reports
- A secret-shape gate fires on test artefacts
- A file moves from a working directory into a repository or a build artefact
- Writing fixtures that construct tokens in the real format

## Evidence
Measured: paired suite runs wrote test-minted token fragments into both the plain log and the structured report, so the secret gate failed by design on every archived artefact. Elsewhere a runner's output truncation was found to protect long credentials and leave short ones intact, so "the value was cut off" was not a property of the path. The adopted rules were to own secret-hygiene checks at the directory level and to re-scan whenever a file crosses a publication boundary.
