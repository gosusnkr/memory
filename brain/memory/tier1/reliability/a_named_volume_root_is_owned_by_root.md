---
id: a_named_volume_root_is_owned_by_root
title: "Compose cannot set the ownership of a named volume's root directory"
kind: memory
tier: 1
topic: reliability
status: active
measured_on: 2026-10-10
tags: [containers, volumes, permissions, deployment]
supersedes: []
source_ids: [tm-phase0-tooling-lessons]
---

## Claim
A named volume's top directory is created root-owned with mode 0755 by the container runtime,
and no compose key changes that. If two services run as different non-root users and must both
write to one shared volume, add a one-shot init service that chowns the directory to a shared
group with group-write mode, and give both services that supplementary group.

## Why
The user directive sets the process user, not the volume's directory. The runtime creates the
mount point before any service starts, and it has no field for the owner, so a service running
as an unprivileged uid gets permission denied on its first write to an empty volume. Changing
either service to run as root to escape this removes the isolation that made them different
users in the first place. A shared supplementary group is the only primitive that grants write
to exactly those two processes and nothing else.

## Apply when
- two containers with different users share one volume
- a container fails with permission denied on a path that exists and is empty
- deciding how a worker and an API will exchange files on disk
- a deployment works on one host and fails on a fresh one with no volume yet

## Evidence
Measured 2026-10-10: an API running as uid 65534 and a worker running as uid 1000 shared a
content volume. The volume root was created root:root 0755 and the API could not write. A
one-shot init service that chowned the content directory to gid 1000 with mode 0770, plus a
supplementary group on both services, fixed it without changing either service's user.

## Anti-pattern
Running the writer as root because the permission error disappears.
