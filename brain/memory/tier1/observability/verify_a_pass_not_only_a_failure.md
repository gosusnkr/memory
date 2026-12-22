---
id: verify_a_pass_not_only_a_failure
title: "Run a new check against a known-good case, not only against the failure"
kind: memory
tier: 1
topic: observability
status: active
measured_on: 2026-10-08
tags: [checks, validation, deployment, false-positives]
supersedes: []
source_ids: [verify_a_pass_not_only_a_fail_a_check_that_cries_wolf_on_every_good_deploy_gets_, an_instrument_asserted_rather_than_exercised_run_a_check_once_against_a_real_cas]
---

## Claim
When you publish a check, a checklist, or a diagnostic, exercise it once on a case you already know is healthy and read its output. A check that reports a problem on every good run is as useless as one that never fires, and it is discovered only after people have learned to ignore it.

## Why
Checks are usually written in the middle of an incident, so they are validated only against the broken state. The healthy state may violate an assumption the author did not know they had - an ordering, a timing, a field that is empty when nothing is wrong. Once a check cries wolf on good runs, its output stops being read, so the next real failure is also ignored.

## Apply when
- Publishing a checklist, gate, or runbook step for others to use
- Adopting a diagnostic written during an incident
- Before making a check blocking in CI or in a deployment pipeline
- Any assertion about ordering or timing between two components

## Evidence
Measured: a newly issued six-step deployment checklist was re-run against an already-healthy deployment instead of only against failures. One step required a process to start after the build finished; the healthy deployment had started it about two minutes before, because the step had the ordering wrong. Running the check on a good case was the only thing that found it.
