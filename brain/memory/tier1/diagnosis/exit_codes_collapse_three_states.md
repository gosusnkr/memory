---
id: exit_codes_collapse_three_states
title: "An exit code can mean yes, no, or not measured: never collapse the third"
kind: memory
tier: 1
topic: diagnosis
status: active
measured_on: 2026-10-08
tags: [shell, exit-codes, tooling, evidence]
supersedes: []
source_ids: [git_merge_base_is_ancestor_has_three_states_0_yes_1_no_128_not_measured_never_co, a_command_that_reports_by_exit_code_or_by_silence_collapses_three_states_into_on, an_exit_code_of_128_is_not_a_no_it_is_not_measured_and_a_verify_step_that_says_a, a_retired_tool_that_still_exits_0_is_a_trap_that_returns_success_and_partial_run]
---

## Claim
Commands that answer a question by exit status usually have a third status for "I could not run". Idioms like `cmd && echo yes || echo no` map that third state onto one of the answers, and it is almost always mapped onto the reassuring one. Branch on the exact code, and print the stderr.

## Why
A boolean rendering of a ternary result loses exactly the case where you had no information. Wrong directory, wrong repository, missing object, or an expired credential all become a confident "no". The resulting false reading is directional: it says "nothing to see", so nobody looks further, and the error that would have explained it has already been discarded.

## Apply when
- Scripting any check whose result is read from an exit status
- Ancestry, membership, or existence checks in version control
- A verification step whose logic says "anything else means no"
- A tool reports a clean result from a directory you did not verify

## Evidence
Measured with a control: an ancestry check was wrapped as `cmd && echo YES || echo NO`, and running it from the wrong directory produced exit 128 (not measured) which the idiom rendered as NO - an announcement that a merge had not landed when nothing had been measured at all. A retired tool in the same estate still exited 0 after being emptied, so callers read success from a command that did nothing.

## Anti-pattern
Reporting "no" when the honest answer is "the check did not run".
