---
id: instruments_are_shared_mutable_objects
title: "Treat measuring tools as shared, versioned objects: never edit one mid-run"
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-05
tags: [instruments, coordination, measurement, reproducibility]
supersedes: []
source_ids: [a_hurried_census_is_the_least_validated_code_in_the_building, a_narrower_instrument_used_to_correct_a_wider_one_always_finds_less_and_always_l, a_script_on_disk_is_a_shared_mutable_instrument_quote_its_mtime, corrected_instrument_blank_dont_annotate_and_key_boundary_on_row_id, each_better_instrument_answers_a_narrower_question_count_the_population_it_canno, mutating_shared_artefact_owes_the_instant, never_edit_a_shared_measurement_instrument_while_a_leg_is_running_version_stamp_]
---

## Claim
A script or query that several people measure with is itself an instrument with a version. Do not edit it while any run is using it; if you must change it, announce the change, stamp results with the version that produced them, and re-take readings that straddle the edit. When you correct an instrument, blank the history you cannot vouch for rather than annotating it.

## Why
Results produced by two versions of the same tool are two different experiments wearing one name, and nothing in the output records which one ran. Whether an in-flight run survives an edit depends on implementation accidents such as whether the file is read once at start, which is not a safety property. A hastily written instrument built to audit a slower one is the least reviewed code in play, and it inherits full authority because it is the thing that judges everything else.

## Apply when
- more than one agent or run uses the same script, query or helper
- fixing a defect in a tool while measurements are in flight
- building a quick tool to check a slower one
- comparing results taken hours or days apart
- an instrument's past output is partly untrustworthy

## Evidence
A shared per-file test driver was edited to fix a pattern defect while another session's leg was running against it, 19 minutes in. No number was corrupted only because the interpreter had already read the script into memory; had the leg relaunched, or had its halves straddled the edit, the comparison would have silently mixed two instruments.

## Anti-pattern
Fixing a shared tool quietly and letting old and new results sit side by side unlabelled.
