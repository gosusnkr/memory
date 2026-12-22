---
id: measure_your_instrument_before_the_system
title: "When a reading surprises you, measure the instrument before reporting the system"
kind: memory
tier: 1
topic: diagnosis
status: active
measured_on: 2026-10-05
tags: [measurement, tooling, instruments, evidence]
supersedes: []
source_ids: [a_missing_pytest_summary_line_can_be_your_own_doubled_q_measure_the_tool_before_, a_text_parsing_measurement_tool_matches_text_that_is_not_a_measurement, never_edit_a_shared_measurement_instrument_while_a_leg_is_running_version_stamp_, a_hurried_census_is_the_least_validated_code_in_the_building, a_retired_tool_that_still_exits_0_is_a_trap_that_returns_success_and_partial_run]
---

## Claim
An unexpected number is a claim about the whole measurement chain: the command, its flags, the pipe, the working directory, and the tool version. Reproduce it with the chain simplified before you attribute it to the system under test. Treat any script you share as a shared instrument - version-stamp its output and never edit it while a run is using it.

## Why
Measurement tools fail in ways that resemble findings. Truncation produces a smaller set, a wrong directory produces an empty one, a doubled flag deletes a summary, and a text-matching parser matches text that is not a measurement. Each of those arrives as a plausible, well-formed answer, so the surprise is attributed to the system - which is both more interesting and more wrong.

## Apply when
- A number is dramatically better or worse than expected
- Before publishing a measurement that changes someone's plan
- Comparing two runs produced by slightly different commands
- Several people are using the same helper script to produce numbers

## Evidence
Measured: a text-matching measurement script counted lines that were not measurements at all, and published a population figure that nobody could reproduce. A second instrument, written quickly to audit a slower one, was the least validated code in the room and produced the headline number. A third reading changed when the same helper script was edited by someone else while a run was using it. The adopted rules were to print the full invocation beside every published number, to version-stamp instrument output, and to announce edits to any shared script.

## Anti-pattern
Publishing a dramatic number before re-running the measurement a second, simpler way.
