---
id: a_mode_is_not_a_boundary_until_you_cross_it
title: "A permission bit is a claim; crossing the boundary as the account is the measurement"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-09
tags: [permissions, verification, filesystem, authz]
supersedes: []
source_ids: [mode_is_not_a_boundary_until_you_cross_it, a_mode_is_a_claim_an_rc_from_su_is_a_measurement_and_a_path_is_as_open_as_its_mo, stat_is_a_claim_su_read_is_an_rc, a_umask_is_captured_at_process_creation_it_is_not_retroactive_and_the_files_you_]
---

## Claim
Do not infer reachability from a permission listing. Attempt the access as the account you are worried about and record the result. Remember that a path is only as open as its most closed ancestor, and that process-level settings such as the file-creation mask apply at creation, not retroactively, and not to files a subprocess already wrote.

## Why
A mode on one directory is a fact about that directory, not about the path or about the account. Inference errors go in both directions - open doors reported closed and closed doors reported open - and both are published with equal confidence. An attempted access returns the composition of every rule in the chain, which is the only quantity anyone cares about.

## Apply when
- Reporting whether a file, directory, or endpoint is reachable by another account
- Hardening a directory that contains evidence or credentials
- Relying on a file-creation mask to protect files
- Reviewing an access finding based on a permission listing

## Evidence
Measured with four people getting it wrong in both directions: two declared a closed path open and two declared an open path closed, and nobody had attempted the access. One verdict was published from the permission bits of the nearest directory while the real boundary was a stricter ancestor. Separately, with a mask of 0022, a file created inside a strictly permissioned directory was itself world-readable - protected by the directory that day and by nothing once copied out.
