---
id: builds_finish_out_of_order
title: "A build that starts earlier can finish later and silently revert live code"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-07
tags: [deployment, ci, ordering, concurrency]
supersedes: []
source_ids: [a_build_that_starts_earlier_can_finish_later_and_silently_revert_live_code, qanas_pipeline_deploy_order_is_finish_order, qanas_ado_pipeline_is_concurrent_and_reorders]
---

## Claim
Where deployment is "whichever run finishes last wins", concurrent builds can roll live code backwards. Serialise deployments, or make the deploy step refuse to publish an artefact older than what is already serving. Never infer what is live from queue or start timestamps.

## Why
Build duration varies with cache state and agent load, so start order and finish order are independent. Each run deploys the code it resolved when it started, and each one is internally correct; the system has no concept of "older", so the last writer wins regardless of age. Every individual run reports success, so there is no failure anywhere to investigate.

## Apply when
- Two changes are merged within the same build window
- A fix that was deployed and verified stops being present later
- Designing a deployment pipeline that can run concurrently
- Reasoning about what is live from a list of builds

## Evidence
Measured from build records: one run queued at 13:21 and finished at 14:01:14 publishing one revision; another queued earlier at 13:15 finished 40 seconds later at 14:01:54 and published an older revision, which became the serving code. The repositories were pipeline resources resolved at job start, so the earlier-queued run carried the older source and overwrote the newer deployment.

## Anti-pattern
Concluding "my change is live" because the build that carried it finished successfully.
