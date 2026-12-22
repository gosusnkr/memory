---
id: declare_self_referential_verification
title: Declare it when your verification depends on the thing being verified
kind: memory
tier: 0
topic: verification/independence
status: active
measured_on: 2026-10-09
tags: [verification, independence, access, method]
supersedes: []
source_ids: [self_referential_verification_of_an_access_model]
---

## Claim
If your probe's own access, environment or tooling is governed by the change you are testing, say so and arrange an independent check. Name the identity and the path the verification depends on. Find a result that would distinguish 'the system works' from 'the system blocked my probe'.

## Why
When a denial is both the expected success signal and the likely failure mode of the instrument, the two outcomes are indistinguishable, and the careless reading scores a broken system as a working one. Declaring the dependency is what makes an independent control necessary rather than optional, and it tells the reader which conclusions the evidence cannot support.

## Apply when
- verifying an access, authentication or permission change
- every available probe uses an identity the change governs
- the expected pass signal is a refusal
- testing a gate with the tooling the gate controls
- reporting that an enforcement change works

## Evidence
Before enforcing a deny-by-default access model, the team noticed that every automated probe authenticated as an account the new model governed. If the model wrongly denied that account, every probe would return a refusal, which is exactly what a careless reader scores as 'enforcement works'.
