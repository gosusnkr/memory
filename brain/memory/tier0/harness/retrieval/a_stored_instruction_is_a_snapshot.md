---
id: a_stored_instruction_is_a_snapshot
title: "A recurring instruction is frozen at the moment it was written"
kind: memory
tier: 0
topic: harness/retrieval
status: active
measured_on: 2026-10-10
tags: [heartbeat, instructions, staleness, harness]
supersedes: []
source_ids: [tm-heartbeat-stale-instruction]
---

## Claim
Any instruction stored for later - a recurring wake-up, a scheduled job prompt, a saved task
description - is a snapshot of the state when it was written, and it does not update itself.
Open each run by reading the live source of truth, treat the stored text as possibly stale,
and rewrite the stored text when the two disagree.

## Why
The stored text and the system both describe the same work, but only the system moves. An
instruction that names a revision, a count, or a next step keeps asserting them after they are
wrong, and an agent that trusts it re-does finished work or reports a stale status as current.
Because each run looks locally reasonable, the loop can repeat for many cycles without anyone
noticing that nothing changed.

## Apply when
- acting on a recurring or scheduled instruction
- a periodic run keeps reporting the same status
- a saved prompt names a revision, a count, or a "next step"
- handing a long-lived task to a job that will run again later

## Evidence
Measured 2026-10-10: a two-hourly recurring instruction named an older revision and no
early-exit condition, and produced repeated no-op runs that re-ran suites and restated
unchanged status. Rewriting it to start from the version control state, to say that the
instruction is a snapshot which may be behind, and to stop when nothing has changed, produced
nine consecutive runs that each checked, reported "unchanged", and ended.

## Anti-pattern
Treating the numbers inside a recurring instruction as the current state of the system.
