---
id: a_refusal_that_confirms_existence
title: "Refuse with not-found when the existence of the object is itself privileged"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-11-03
tags: [authorization, api, disclosure, errors]
supersedes: []
source_ids: []
---

## Claim
When a caller is not allowed to see an object, answer as if the object does not exist. A
forbidden response tells an unauthorised caller that the identifier is real, which turns the
endpoint into an existence oracle: an attacker enumerates identifiers and separates "real but
denied" from "not real" by status code alone. Reserve forbidden for cases where the caller is
already entitled to know the object exists.

## Why
Authorisation decides what a caller may learn, and existence is something they learn. The two
refusals carry different information even when neither returns a body, and the difference is
machine-readable at scale. The same reasoning applies to timing, error text and response size:
any channel that differs between "denied" and "absent" leaks the same bit.

## Apply when
- choosing the status code for an access-control failure
- reviewing an endpoint that takes an identifier a caller may not own
- an API returns forbidden for objects belonging to other tenants
- designing enumeration-resistant lookups

## Evidence
Adopted 2026-11-03 as a standing rule for a control plane whose objects are evidence
artifacts: a forbidden response would confirm that an artifact with that identifier exists,
which is itself the sensitive fact. Denial is served as not-found throughout, and the contract
tests assert the not-found shape.

## Anti-pattern
Returning forbidden because it feels more honest than pretending the object is absent.
