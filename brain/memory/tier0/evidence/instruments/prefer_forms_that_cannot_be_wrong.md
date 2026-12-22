---
id: prefer_forms_that_cannot_be_wrong
title: Prefer a form that cannot be wrong over one that happens to be right
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-09
tags: [evidence, tooling, robustness, method]
supersedes: []
source_ids: [a_passing_measurement_is_evidence_about_this_instance_not_about_the_next_hand_th, git_date_format_ignores_tz_and_pastes_a_typed_z_onto_local_time_date_format_loca, prefer_a_form_that_cannot_be_wrong_over_a_form_that_happens_to_be_right_correct_]
---

## Claim
When two ways of getting a value give the same answer, choose the one whose correctness does not depend on context you must remember to supply. Prefer values the producer emits whole over values assembled from a setting plus a literal you typed. Demote a fragile form explicitly; delete a false one.

## Why
Correctness by coincidence is correctness that survives only until the command is copied without its environment, or until a second person uses it. A form that is right because two settings happen to agree gives no warning when one of them changes; a form that carries its own meaning cannot be separated from it. Fragile forms also spread: the memorable fragment is what gets pasted, not the prefix that made it true.

## Apply when
- two commands give the same answer and you are choosing which to publish
- a recipe depends on an environment variable, working directory, or shell setting
- writing a command other people will copy
- correcting a tool invocation that was wrong for a subtle reason
- a literal in your output means something the tool did not assert

## Evidence
A time-formatting invocation printed true values only because an environment variable was set and a literal zone marker was typed in the format string; without the prefix it printed local time wearing a UTC marker, four hours wrong. The robust alternatives (an epoch integer, or a strict format that carries its own offset) have nothing to spell wrong and nothing to forget.

## Anti-pattern
Publishing the fragile invocation because it was the one that worked for you.
