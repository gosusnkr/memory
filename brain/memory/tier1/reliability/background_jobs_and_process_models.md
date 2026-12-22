---
id: background_jobs_and_process_models
title: "Scheduler and lifecycle code must respect the process model that will run it"
kind: memory
tier: 1
topic: reliability
status: active
measured_on: 2026-10-02
tags: [schedulers, gunicorn, concurrency, startup]
supersedes: []
source_ids: [never_start_apscheduler_with_a_persistent_jobstore_in_a_module_body, gunicorn_preload_runs_app_lifecycle_code_in_the_master_pre_fork, per_process_scheduler_guards_do_not_deduplicate_across_gunicorn_workers]
---

## Claim
Do not start background schedulers from module import. Under a pre-forking server, import-time startup runs in the master before forking, and per-process deduplication settings do not deduplicate across workers, so each worker runs every job. Start background work from an explicit, once-per-deployment entry point.

## Why
Import is triggered by whoever imports the module - a worker, a management command, a test - so the lifecycle is attached to the wrong event. Pre-forking makes the master a participant it was never meant to be, and the per-process coalescing options protect only within one process while the job store is shared. The result is duplicated executions scaling with worker count, which looks like a data bug rather than a deployment one.

## Apply when
- Adding periodic or background work to a web service
- A job runs more times than it was scheduled
- Reviewing startup code in a module body or an import side effect
- Changing the worker count or the preload setting of an application server

## Evidence
Verified against a real boot: with preloading, the server imports the application module in the master before forking, so any scheduler start in that import runs there. A persistent job store stores jobs as textual references, so a due job can execute in the master at import time. With N workers each running its own scheduler against one shared store, per-process coalescing and single-instance settings do not deduplicate, and every job ran N times.
