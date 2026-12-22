---
id: compose_invents_a_default_network
title: "A service with no network key gets an invented default network"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-10
tags: [containers, compose, networking, deployment]
supersedes: []
source_ids: [tm-phase0-tooling-lessons]
---

## Claim
Every compose service that omits a networks key is attached to an implicit default network
that the tool creates for the project. Give every service an explicit network, or no network
at all when it only touches a volume, and declare any network that another file also names as
external so a second project cannot create a private one under the same name.

## Why
The implicit network is created by the project, not shared with it. When the implicit name
collides with a network an operator or another compose file already created, the runtime finds
an existing network whose project label does not match what it expects, and the whole `up`
fails on a label check rather than on anything related to the service that caused it. The
error names the network, not the service with the missing key, so the cause is several steps
away from the message.

## Apply when
- adding a one-shot init or migration service to a compose file
- two compose files refer to the same network by name
- an `up` fails with a network label or ownership error
- a service is unexpectedly reachable from containers it should not see

## Evidence
Measured 2026-10-10: a one-shot init service with no networks key made the project invent a
default network whose name collided with the explicitly declared one, and every `up` failed a
label check expecting "default". Setting the init service to no network at all fixed it; it
only needed a volume. Declaring the shared network external stopped the other file from
inventing its own.

## Anti-pattern
Leaving the networks key off a helper service because it "does not need the network".
