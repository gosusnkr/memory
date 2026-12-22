---
id: pipelines_pin_source_before_your_merge
title: "A pipeline pins its sources at a moment you do not control: read the deployed revision back"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-06
tags: [deployment, ci, verification, merge]
supersedes: []
source_ids: [pipeline_resources_pin_refs_heads_main_at_job_start_check_notstarted_not_queue_t, a_notstarted_build_can_still_miss_your_merge_the_pipeline_pins_the_repo_at_queue, qanas_deploy_2972_a_push_that_lands_after_you_queue_is_not_in_the_run_read_the_d, green_means_what_i_built_works_not_your_change_is_live]
---

## Claim
A run resolves the branches it builds at a definite instant - queue time, job start, or checkout - and anything merged after that instant is not in it, while the run still reports success. The only reliable confirmation is to read the revision actually serving and compare it with the branch tip.

## Why
"Green" is a true statement about what the pipeline built, not about what you merged. Nothing in the output says "your commit was not included", because from the pipeline's point of view nothing was wrong. Queue-time reasoning fails in both directions: a run can be queued after your merge and still miss it, or still be waiting and already have pinned older sources.

## Apply when
- You merged a change and queued or waited for a deployment
- A verified fix is absent from the running system
- Writing a rule such as "queue after the merge lands"
- Two people deploy within a few minutes of each other

## Evidence
Measured: two people lost merged commits within ten minutes of each other by pushing just after queueing a run. In another case a run showed as not-started at the moment of a merge, so the merger waited by the stated rule; the run's checkout did not happen for another eleven minutes and still deployed an older revision. The durable fix was to read a build identity from the running service and compare it with the branch tip.
