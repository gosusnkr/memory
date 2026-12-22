---
id: cross_the_boundary_as_the_principal
title: A permission is a claim until you cross the boundary as the account you worry about
kind: memory
tier: 0
topic: verification/boundaries
status: active
measured_on: 2026-10-10
tags: [verification, access, security, boundaries]
supersedes: []
source_ids: [a_401_on_an_empty_header_proves_nothing_send_a_junk_credential_to_test_an_auth_e, a_mode_is_a_claim_an_rc_from_su_is_a_measurement_and_a_path_is_as_open_as_its_mo, mode_is_not_a_boundary_until_you_cross_it, stat_is_a_claim_su_read_is_an_rc]
---

## Claim
To test access, attempt the action as the identity in question and quote the result code. Declared modes, roles, policy text and configuration are claims about a boundary, not measurements of it. Use a deliberately invalid credential rather than no credential, so that the test distinguishes 'rejected' from 'nothing was offered'.

## Why
A declared setting and the effective behaviour are produced by different layers, and the layers that actually decide include ones you did not read: parent directories, proxies, decorators, defaults. Testing with an empty credential proves only that something requires a credential, which is true of almost every endpoint and therefore discriminates nothing.

## Apply when
- asserting that something is protected, private or inaccessible
- reviewing file modes, roles or policy configuration
- probing an authentication or authorisation edge
- a protection depends on a containing directory or an upstream layer
- signing off an access-control change

## Evidence
A directory reported as owned by a privileged account with restrictive mode was a claim; the measurement was attempting to read it as the other account, which returned permission denied with a specific result code. The same session noted that a file protected only by its parent directory is one move away from being exposed, so the setting that mattered was the one on the file.

## Anti-pattern
Reading configuration and reporting the boundary as verified.
