---
id: a_reading_without_its_date_expires
title: A reading without its full date is a label that expires
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-09
tags: [evidence, timestamps, scope, reporting]
supersedes: []
source_ids: [a_bare_hh_mm_ssz_is_correct_until_midnight_a_clock_helper_that_omits_the_date_sh, a_blanket_date_declaration_is_only_safe_for_a_file_that_sits_inside_one_utc_day_, a_blanket_per_file_date_declaration_is_only_safe_if_the_file_sits_inside_one_utc, a_clock_reading_without_a_date_is_not_a_reading_and_a_defect_with_a_fuse_passes_, a_clock_reading_without_a_date_is_not_a_reading_bare_hh_mm_ssz_stamps_expire_at_, a_timestamp_without_its_date_is_a_label_without_its_scope_and_it_is_correct_unti, read_what_the_file_says_about_itself_first_but_a_file_also_states_targets_not_on, run_the_span_test_before_declaring_a_date_and_check_the_instrument_that_verifies]
---

## Claim
Write the full date with every time you publish, and the full scope with every value. A bare time of day is unambiguous only while every reader stays inside the same day, and it silently becomes a question afterwards. Before applying one date to a whole file or batch, check that its contents actually fall inside that single day.

## Why
A defect with a fuse passes every review taken before the fuse burns. While the work is in flight, author and reader share the missing context, so the bare label reads as correct and no review can fail it. The context disappears later, at a moment when nobody is looking, and the value cannot be repaired because the information needed to repair it was never written down.

## Apply when
- emitting a time into a shared file, message or report
- writing a helper that formats times for other people
- declaring one date for a document, directory or batch of results
- reading someone else's bare time label and about to reason from it
- any value whose meaning depends on when or where it was written

## Evidence
Measured in a shared report directory: a five-hour session wrote about 1158 bare `HH:MM:SSZ` stamps across 51 files, produced by one shared helper that formatted only the time. They were unambiguous until the next midnight, when one external reader could no longer parse a stated deadline. Four workers had used the helper because the first one did, and nobody had written down what it omitted.

## Anti-pattern
Deciding that a bare stamp is fine 'because we are all working today'.
