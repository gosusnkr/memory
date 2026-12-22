---
id: a_control_must_be_able_to_fail
title: A control that cannot fail is not a control
kind: memory
tier: 0
topic: verification/controls
status: active
measured_on: 2026-10-07
tags: [verification, controls, detectors, testing]
supersedes: []
source_ids: [a_control_that_errors_is_not_a_control_red_on_parent_can_be_red_for_the_wrong_re, a_guard_must_prove_it_can_read_its_subject_not_just_decide_correctly, a_guard_seen_only_silent_has_not_been_seen_working, before_adopting_an_alert_ask_what_makes_it_read_healthy_while_broken, byte_identical_404s_make_a_control_unfalsifiable, force_the_condition_a_fix_that_removes_a_failure_also_removes_the_evidence_its_d, inversion_test_for_detectors_name_one_instance_of_the_defect_that_makes_this_det, test_a_verification_rule_with_a_negative_case_and_hand_over_shas_not_branches, validate_a_detector_on_a_corpus_where_you_already_know_the_answer_a_gate_s_floor]
---

## Claim
Every guard, control or detector must be observed in both states before you rely on it. Force the condition it claims to catch and watch it react, and make it print a non-silent line on the healthy path naming the values it compared. Ask directly: name one instance of the defect that would make this detector report health.

## Why
Silence is shared by 'ran and approved', 'never ran' and 'ran against the wrong thing', so a silent pass carries no information. Detectors derive their signal from some property of the system; when the defect itself can set that property to the healthy value, the detector reports health because the defect happened, and it is least reliable exactly when the damage is largest. A control that errors or that points at a place where both outcomes look identical produces a confident, well-formed answer that stops the reader looking.

## Apply when
- adopting or writing a guard, alarm, gate or health check
- a check has only ever been seen passing
- a probe returns the same response for 'wrong address' and 'denied'
- a fix removes the failure that was the only evidence the detector works
- building a baseline control that is supposed to fail
- Adopting an alert, gate, or health check
- Shipping a detector and its fix in the same change
- A detector has never fired since it was installed

## Evidence
A deployment guard was written with three intended outcomes; on its first real run the logs contained zero occurrences of any of its keywords and the verification surface carried no guard line at all, so nobody could tell whether it had run. A separate probe compared two paths that returned byte-identical 404s, which made the control unable to fail. In a third case a 'red at base' control errored instead of failing, so it proved nothing about the behaviour it was meant to pin.

Also measured, in engineering practice: Measured: an alarm for truncated model output read its signal from a field inside that same output, so the truncation that should have fired it switched it off instead; the working shape was to count the healthy event at parse time and compare the count to the expected number afterwards. In another case a detector for killed engines shipped alongside a timeout increase, so every later run exercised the success path and the "live proof" only proved that a completing engine reports completion. A check adopted on the strength of one observation was found to be unable to read its subject at all.

## Anti-pattern
Accepting a quiet pass as evidence, or leaving the healthy path silent.
