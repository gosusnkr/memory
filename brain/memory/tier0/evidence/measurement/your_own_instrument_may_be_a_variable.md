---
id: your_own_instrument_may_be_a_variable
title: Check whether your own measuring is one of the variables
kind: memory
tier: 0
topic: evidence/measurement
status: active
measured_on: 2026-10-08
tags: [measurement, confounds, shared-systems, diagnosis]
supersedes: []
source_ids: [check_whether_your_own_instrument_is_one_of_the_variables, check_whether_your_own_instrument_is_the_load_in_a_shared_estate_check_colleague, in_a_shared_estate_the_workload_list_does_not_contain_your_colleagues_check_whet, on_a_1_worker_gevent_sqlite_server_there_is_no_harmless_read_agents_measuring_a_, qanas_agent_stalls_manufacture_degraded_scans]
---

## Claim
On a shared or capacity-limited system, treat your own probes, suites and diagnostic calls as part of the workload. Before accepting a performance or reliability observation, check what you and your colleagues were running at the time. On a constrained service there is no free read.

## Why
An instrument that consumes the same resource it measures produces readings that are partly about itself, and the effect is invisible in the system's own work list, which does not contain your sessions. The confound survives being explained: knowing about it does not stop people prescribing the same probe as the next discriminator.

## Apply when
- diagnosing slowness, stalls, contention or flakiness
- several agents or jobs share one machine, service or database
- a diagnostic call is expensive relative to the system's capacity
- a timing result cannot be reproduced on a quiet system
- proposing another probe to discriminate between causes
- Measuring latency, throughput, or timeouts on a shared machine
- A failure reproduces only when you are actively testing
- Several people or agents are investigating the same system

## Evidence
Four agents spent an hour treating 'the box stalls randomly' as a product defect. The stalls were their own diagnostic calls: one endpoint ran about 67 seconds on a single-worker service and blocked every other request. Proof chain: 15 of 15 control calls at 15 milliseconds in a window with no such call, then one call fired and the control route was dead at +12, +24 and +36 seconds and returned at +46. After the write-up, the same call was prescribed again as a discriminator and copied into a closing report two minutes later.

Also measured, in engineering practice: Measured: a scan failed on a read timeout against an internal endpoint, and two candidate causes - a broken dependency and self-inflicted contention - looked identical from the outside. The evidence that settled it was the concurrency on the box at that moment. Separately, a single slow request on a one-worker service made four unrelated requests take the same ~83 s and return within 0.02 s of each other when it finished, so any concurrent probe both suffered and caused the symptom.

## Anti-pattern
Treating your own load as neutral because it is 'just a read'.
