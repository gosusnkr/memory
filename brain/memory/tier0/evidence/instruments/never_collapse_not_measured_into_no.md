---
id: never_collapse_not_measured_into_no
title: Keep 'not measured' separate from 'no'
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-09
tags: [evidence, errors, exit-codes, instruments]
supersedes: []
source_ids: [a_command_that_reports_by_exit_code_or_by_silence_collapses_three_states_into_on, an_error_converted_into_an_empty_result_is_a_shipped_defect_failure_becomes_indi, an_exit_code_of_128_is_not_a_no_it_is_not_measured_and_a_verify_step_that_says_a, git_merge_base_is_ancestor_has_three_states_0_yes_1_no_128_not_measured_never_co]
---

## Claim
A command that answers by exit code or by silence usually has at least three outcomes: yes, no, and could not be measured. Write checks that name all three, and never use wording such as 'anything other than 0 means no'. An error turned into an empty result is a shipped defect, because failure then looks identical to a clean answer.

## Why
Error states carry no information about the subject, only about the attempt, so folding them into either answer manufactures a confident claim out of a failed measurement. Which direction the false reading takes is decided by the wording of the check rather than by the system, and the usual wording puts the error on the side that announces something. The same collapse happens in code whenever an exception is converted into an empty list.

## Apply when
- writing a verification step around a command's exit code
- a check may run in a different directory, repository or account than it was written for
- wrapping a call in error handling that returns a default
- reading an empty result from something that could have failed
- documenting a manual verification procedure for other people

## Evidence
A walkthrough step read 'expect 0 = reachable, anything else = the fix is not in the served tree'. The underlying command exits 0 for yes, 1 for no, and 128 when it cannot resolve the object, for example when run in the wrong repository. An operator in the wrong directory would have announced a false failure to the owner.

## Anti-pattern
Collapsing a tool's error into whichever answer your check was hoping for.
