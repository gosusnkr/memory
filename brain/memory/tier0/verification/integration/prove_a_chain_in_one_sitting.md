---
id: prove_a_chain_in_one_sitting
title: Prove an end-to-end chain by running every link once, in order, on one build
kind: memory
tier: 0
topic: verification/integration
status: active
measured_on: 2026-10-09
tags: [verification, end-to-end, integration, evidence]
supersedes: []
source_ids: [a_chain_is_only_proven_when_one_worker_runs_every_link_in_one_sitting_on_one_bui, a_fix_is_only_shipped_on_the_paths_you_tested_it_on_an_instrument_installed_on_o, an_n_equals_1_smoke_test_cannot_exercise_a_batch_shaped_defect]
---

## Claim
Hop-by-hop proofs taken on different days and versions do not add up to a working chain. Run every link in order, in one sitting, against one build, and record the version at the start and the end. A single successful pass proves liveness only; it says nothing about behaviour at volume.

## Why
Each hop is proven under its own conditions, and the defects that matter live between hops: timing, silent degradation, state that only the previous step creates. Those are invisible to any single-hop test and to any test run against a different version. Scope must also be labelled on the pass line, because a one-item run cannot exercise bulk-shaped failures.

## Apply when
- claiming a pipeline, loop or workflow works end to end
- the evidence consists of separate proofs taken at different times
- a demonstration is being prepared for someone else
- a smoke test passed with one item
- a step depends on state produced by an earlier step

## Evidence
Individual hops of an eight-step loop had each been proven on different days and builds. Running all eight in order on one build, with the version verified at start and end, found three defects no single-hop proof could find, including a step that timed out so that the expected effect silently did not apply on the first pass, and only a second run proved the mechanism worked at all.

## Anti-pattern
Assembling a chain proof from evidence collected at different times.
