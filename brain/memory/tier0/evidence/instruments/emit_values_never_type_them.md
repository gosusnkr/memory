---
id: emit_values_never_type_them
title: Emit every value from the tool that produced it; never type one from memory
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-09
tags: [evidence, timestamps, fabrication, discipline]
supersedes: []
source_ids: [a_fabricated_monotonic_clock_passes_every_test_but_an_independent_source_and_for, a_hand_typed_timestamp_series_increments_plausibly_and_is_indistinguishable_from, a_prose_clock_drifts_forward_and_its_only_checked_property_is_order_three_worker, a_prose_clock_is_a_stale_copy_of_the_last_machine_reading_you_looked_at_and_a_ty, a_prose_timestamp_has_no_single_referent_measurement_writing_and_publication_are, a_stamp_you_emit_has_seconds_a_stamp_you_type_has_a_round_minute_the_one_pass_au, a_typed_frame_does_not_become_a_produced_frame_by_being_inside_a_helper_emit_iso, before_writing_a_hand_typed_value_ask_whether_the_artefact_can_carry_a_later_cor, emit_timestamps_from_a_program_never_retype_them_into_prose_the_implication_is_o, hand_decoded_epochs_constant_offset, never_compose_a_citation_and_its_referent_in_one_action_run_the_command_read_the, no_shape_based_detector_can_see_a_hand_copied_machine_value_only_the_pre_write_q, prose_clock_drift_typed_timestamps_run_ahead, root_cause_of_a_whole_class_a_human_supplying_a_frame_the_producer_did_not_produ, safe_timestamp_forms_share_one_property_the_producer_emits_the_frame_and_leaves_, the_round_minute_tell_a_stamp_you_emit_has_seconds_a_stamp_you_type_has_a_round_]
---

## Claim
Any value you can read from a program must be printed by that program into the artefact you publish. Never retype a number, timestamp, identifier or hash into prose, even if you looked at the real one a minute ago. If a helper formats the value, the helper must emit the whole frame (for example `isoformat()`), not a template with a slot a human fills.

## Why
A typed value is an answer to 'what do I remember it being', not 'what is it'. Memory of a running session drifts in one direction: writing takes longer than it feels, so hand-written clock labels run ahead, and each new label is copied from the last remembered one rather than re-read. The drift is invisible from inside because the only property the author checks is that the series increases. The same mechanism applies to any value a human copies between two actions: the copy is correct at the moment of looking and unverifiable afterwards.

## Apply when
- writing a timestamp, duration, count or identifier into a report, message or commit
- a helper exists that could print the value but printing feels slower than typing it
- quoting a value you measured earlier in the session
- reviewing someone's prose that contains stamps or counts with no visible producer
- deciding whether a published value can be audited later

## Evidence
Measured over one night in a multi-agent session: one agent hand-typed the time label on fifteen successive corrections; against its own machine-written commit times the error grew monotonically from +2 to +19 minutes, while that same agent was auditing other agents' timestamps. Two colleagues disclosed the same defect, one about 62 minutes fast over nine hours, one with labels in the future. A separate audit of 17 messages found 31 round-minute labels, all hand-typed, and 56 second-precision stamps, all program-emitted, with no counterexample either way.

## Anti-pattern
Treating a typed value as safe because it 'looked right' or because it sits inside a helper function. A round-minute stamp in prose is a reliable signal that nobody read a clock.
