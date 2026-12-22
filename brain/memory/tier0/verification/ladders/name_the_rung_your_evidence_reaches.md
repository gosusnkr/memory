---
id: name_the_rung_your_evidence_reaches
title: "Name the rung your evidence reaches: present, imported, executed, published"
kind: memory
tier: 0
topic: verification/ladders
status: active
measured_on: 2026-10-08
tags: [verification, evidence, coverage, ladders]
supersedes: []
source_ids: [a_field_can_be_executed_and_never_published_the_ladder_needs_a_sixth_rung_engine, a_field_written_and_never_read_is_not_a_record_find_the_gap_between_a_stage_s_in, derived_properties_belong_in_the_shared_helper_not_per_route, executed_means_we_started_it_a_verdict_needs_it_finished_engineering_coverage_v1, four_rungs_reachable_present_imported_executed_a_module_with_green_tests_and_no_, predict_the_rung_you_will_measure_a_route_can_dress_a_null_column_with_a_derived]
---

## Claim
State which level of 'it works' you actually measured: the change is reachable, the code is present, the module is imported, the code executed, the result finished, the value was published to the surface people read. Each rung needs its own evidence and the lower ones do not imply the higher ones. Predict the rung you intend to measure before you measure.

## Why
Each check in the chain passes for its own reason, so several can be green while the behaviour is dead: code can be present but never imported, imported but never called, executed but never finished, finished but never rendered. Reachability checks in particular cannot fail in the presence of a wholesale overwrite. Without naming the rung, a weak check borrows the authority of a strong one.

## Apply when
- about to report work as done, finished or working
- claiming that a change is live, used or effective
- verifying a merge, migration or deployment
- a module has green tests but may have no caller
- a value is computed but may not reach any surface
- reporting coverage of an automated run
- Claiming a change is live or a feature works
- After a merge, especially one that touched files other people changed
- Auditing whether a module or function is used

## Evidence
After a whole-file overwrite deleted 254 lines belonging to three workers, three different checks each passed while the code was dead. The team wrote the ladder: an ancestry check cannot fail when a file is clobbered; a token count must be quoted for both the parent and the merge, because zero without a baseline means 'deleted' and 'never existed' at once; import and execution each need their own evidence; and a field can execute and still never be published.

Also measured, in engineering practice: Measured after a merge in which a whole-file copy deleted 254 lines belonging to three people: three different checks each passed while the code was dead. Later work added a sixth distinction after a field was computed and stored but never serialised into the API payload that consumers read - executed, and still invisible. In another case a triage stage reported "done" after silently declining to process 6 of 20 items; the exclusion was recorded at the input and nothing compared input to processed.

## Anti-pattern
Quoting a reachability or presence check as proof that something runs.
