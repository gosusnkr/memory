---
id: a_fake_store_validates_what_the_real_one_does_not
title: "A test double enforces model rules the real store never sees"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-09
tags: [testing, contracts, persistence, doubles]
supersedes: []
source_ids: [threat_machina_store_divergence_pattern]
---

## Claim
When one contract suite is parameterised over an in-process double and a real database, the
double is the weaker half: it builds typed objects and inherits their validation, while the
database receives raw text and inherits nothing. Never report a work item as done on a green
run of the double alone. Run the real-backend parameterisation before any claim about storage
behaviour, and when adding a guard, confirm it is the real-backend case that goes red when the
fix is removed.

## Why
A double usually stores the same objects the application constructs, so every field passed
through a constructor, a type, or a validator on the way in. A SQL backend writes the values
the caller handed it. Any rule that lives in the model rather than in the schema is therefore
enforced in the double and absent in the database, and a defect of that shape passes the fast
half of the suite by construction. The two halves do not sample the same behaviour, so the
green one carries no information about the other.

## Apply when
- a store, repository, or gateway suite runs over both a memory implementation and a real one
- the real-backend cases are being skipped because the database is not reachable
- declaring persistence work complete from a suite that ran in seconds
- writing a guard for behaviour that only the real backend can get wrong

## Evidence
Measured 2026-10-09 on a control plane with two store implementations behind one port. Every
store-divergence defect found during that phase - a missing row reported as a duplicate-key
refusal, and an unreadable idempotency key that reached the database and produced a 500 on a
later claim - passed under the memory parameterisation and failed only under SQL. The suite
reported 93 passed and 67 skipped when the database was unreachable; those 67 were exactly the
cases that could see the defects.

## Anti-pattern
Quoting a green suite total that was produced with the real backend skipped.
