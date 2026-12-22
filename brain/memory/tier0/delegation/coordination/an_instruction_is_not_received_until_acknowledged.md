---
id: an_instruction_is_not_received_until_acknowledged
title: An instruction is not received until the receiver acknowledges it
kind: memory
tier: 0
topic: delegation/coordination
status: active
measured_on: 2026-10-09
tags: [coordination, acknowledgement, delegation, communication]
supersedes: []
source_ids: [adjacent_question_defect_shape_and_the_reader_with_standing_control, an_observation_instrument_that_reads_transcripts_is_contaminated_by_its_own_inve, announce_before_merge_fails_if_you_announce_and_merge_in_the_same_minute_and_a_t, announce_then_wait_for_an_ack_not_a_send_receipt, destructive_lever_through_uncontrolled_queue_must_announce_and_hold_its_window, fault_injection_must_announce_its_own_window_and_you_must_time_the_workload_not_, publishing_a_measurement_to_the_person_it_names_is_the_only_review_control_that_]
---

## Claim
Wait for an explicit acknowledgement before assuming a message landed, especially when you are changing a shared rule or expecting someone to stop. Publish an announcement where the affected people actually read, name them, and say when it takes effect. Silence is not consent and a file nobody is watching is not a notification.

## Why
Delivery and attention are different events: a message can arrive while its recipient is mid-task and never be read, and the sender has no way to tell those apart. For shared conventions this is costly, because the sender then acts as if the new rule is in force while others continue under the old one, and both sides blame the other's output. Naming recipients converts a broadcast into an addressed obligation that someone can be seen not to answer.

## Apply when
- changing a convention, format or shared rule mid-flight
- asking another agent to stop, pause or hand something over
- an announcement affects specific named people
- you are about to act as if your message was read
- publishing to a file, channel or directory as a way of informing people

## Evidence
During one multi-agent night several conventions were 'announced' into a shared directory and then treated as in force. Workers who had never read the directory kept using the old format, and the resulting mismatches were investigated as defects until the announcements were addressed to named recipients with an explicit acknowledgement.

## Anti-pattern
Treating 'I posted it' as 'they know'.
