---
id: a_content_addressed_store_must_rehash_on_read
title: "Re-hash content-addressed bytes when reading them, not only when writing"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-10
tags: [storage, integrity, hashing, corruption]
supersedes: []
source_ids: [tm-phase0-tooling-lessons]
---

## Claim
A store that names a file by the hash of its content must recompute that hash when it serves
the bytes and raise a distinct corruption error on mismatch. Without the read-side check, the
store is asserting integrity from a filename. Prove the check is live with a test that
corrupts a stored file and expects the error.

## Why
The write-side hash proves what was stored at that moment. Everything after it - a truncated
restore, a partial copy, a bad disk, an operator editing a file - changes the bytes without
changing the name, and a reader that trusts the path cannot see it. Corruption discovered at
read time is a contained error; corruption discovered later, after the bytes were served as
evidence, is indistinguishable from the content having always been wrong.

## Apply when
- designing or reviewing a blob, artefact, or evidence store keyed by digest
- a store's integrity claim rests on the file name or on a database column
- deciding what a restore drill should verify beyond file counts
- writing the test that proves an integrity check exists

## Evidence
Measured 2026-10-10 on an evidence body store: reads re-hash the file and raise a typed
corruption error, and a test that writes a stored file with altered bytes and expects that
error is what demonstrates the check runs. Writes go through a temporary file, an fsync, and a
rename, so a crash leaves a temporary file rather than a short body under the real name.

## Anti-pattern
Calling a store content-addressed when only the writer ever computes the hash.
