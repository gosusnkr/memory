---
id: synthetic_traffic_must_not_teach_the_system
title: "Synthetic runs must not write to shared state the product learns from"
kind: memory
tier: 1
topic: reliability
status: active
measured_on: 2026-10-05
tags: [testing, production, synthetic, data-integrity]
supersedes: []
source_ids: [synthetic_runs_must_never_teach_the_product_a_5_second_fire_drill_wrote_a_servin, per_entity_exclusion_flag_breaks_when_synthetic_and_real_share_the_entity, a_synthetic_run_that_writes_to_a_shared_learning_surface_contaminates_it, fault_injection_must_announce_its_own_window_and_you_must_time_the_workload_not_]
---

## Claim
Health checks, fire drills, and canary runs must be unable to write to any surface that influences real behaviour - learning stores, aggregates, baselines, suppression rules. Scoping by entity is not enough, because entities get reused. Fault injection must also announce its own window and measure the workload, not the lever.

## Why
Synthetic input is shaped to be cheap, not representative, so whatever the system learns from it is wrong in a systematic direction. An entity-level exclusion flag only holds while the entity is dedicated to synthetic traffic; a re-scope onto a real entity silently turns the exclusion into a filter over real data. And because synthetic runs are designed to be unremarkable, the contamination is found by provenance census, not by alerts.

## Apply when
- Adding a smoke test, canary, or fire drill that exercises a write path
- A test tenant, project, or account is re-pointed at a real one
- A system learns from its own outputs
- Running destructive or fault-injection experiments against shared infrastructure

## Evidence
Measured: a five-second synthetic scan of a throwaway directory ran on every deployment to prove the system answered. It wrote a learned suppression pattern with an empty scope, which then applied across the whole estate. It was found by a provenance census, not by any alert. Separately, a fault-injection run spent 25 minutes in a queue, so the detector it was meant to trigger measured a window in which nothing was happening and reported a true, useless zero.
