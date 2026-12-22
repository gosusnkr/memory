---
id: slow_down_when_the_stakes_rise
title: When something looks catastrophic, slow down and measure before acting
kind: memory
tier: 0
topic: diagnosis/composure
status: active
measured_on: 2026-10-09
tags: [composure, escalation, incidents, evidence]
supersedes: []
source_ids: [panic_selects_the_command_proportionate_to_the_embarrassment_not_the_one_that_ad]
---

## Claim
On a frightening signal — data apparently lost, a security exposure, a production outage — take the cheap read before the expensive action. Confirm the loss from the system that owns the data, capture evidence before changing anything, and avoid destructive remedies until the diagnosis is measured. Report what you know and what you have not yet checked, separately.

## Why
Urgency compresses the gap between observation and action, which is exactly where diagnosis lives, so the first remedy is aimed at the most alarming reading rather than the measured one. Emergency actions are also the least reversible and most often destroy the evidence needed to understand what happened, so a wrong first move can convert a recoverable incident into a permanent one.

## Apply when
- a signal suggests data loss, breach or outage
- the proposed remedy is destructive or irreversible
- you are about to act faster than you can verify
- evidence would be destroyed by the fix
- reporting an incident while the facts are still incomplete

## Evidence
Across one night of incident work, the costly moves were consistently the fast ones: killing a job that was progressing, deleting a file to remove an exposure instead of rotating the credential, and re-running a job before its first results were read, each removing the evidence that would have settled the diagnosis.

## Anti-pattern
Acting on the most alarming interpretation because it is the most urgent one.
