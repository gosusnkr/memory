---
id: publish_the_output_the_tool_produced
title: Publish the tally the tool printed, and read its machine-readable artefact
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-09
tags: [evidence, measurement, tooling, reporting]
supersedes: []
source_ids: [grep_c_counts_lines_not_matches_and_a_sum_equals_total_check_cannot_catch_it, never_diff_two_runs_through_a_truncating_pipe, never_pipe_a_long_regression_run_through_tail_n_you_destroy_the_only_line_you_ne, print_the_keys_not_the_container_and_the_agent_transcript_is_the_widest_read_fil, publish_the_tally_the_tool_prints_not_the_one_you_count, read_the_junit_xml_for_skipped_not_the_summary_line_a_wrapper_that_silently_skip, tb_no_keeps_the_failure_message_in_the_junit_xml_read_the_message_field_before_t, truncation_protocol_and_replay_across_lossy_boundary, when_a_log_is_the_only_instrument_measure_its_window_before_trusting_it_tail_60_, whole_suite_timeout_kills_pytest_before_summary_grep_failed_is_vacuous]
---

## Claim
Take published numbers from the tool's own output, never from a count you did by eye. Prefer the structured artefact (a result file, XML, JSON) over the human summary line, and keep the full output on disk. Never pipe a long run through a truncating filter: write everything to a file and read the part you need from the file.

## Why
A human step between the measurement and the sentence is a place where an error can enter that no later check can see. Internal consistency does not help: a sum that reconciles validates arithmetic, not the counter, and both addends can come from the same wrong instrument. Truncation is worse than a wrong number because it destroys the evidence silently; the surviving text looks like a complete reading, and a run that was killed before printing its summary leaves output that a naive grep scores as a pass.

## Apply when
- copying a count out of a terminal into a report
- running anything long enough that you will summarise it
- a summary line and a detailed artefact disagree, or only the summary was kept
- counting occurrences with command-line tools
- a pass was concluded from the absence of failure text

## Evidence
A hand-counted census was published as '6 / 15 / 15' while the script's own tally was '6 / 14 / 16'; both summed to 36, so the error was invisible in the only place a reader checks. In the same session, `grep -c` was twice reported as a count of matches when it counts lines, giving 14 for 12 and 10 for 11. A sixty-minute regression run piped through `tail -5` kept only error lines and discarded the summary, making the 'before' half unrecoverable without re-running.

## Anti-pattern
Quoting a number you reconstructed by eye, or keeping only the tail of a long run.
