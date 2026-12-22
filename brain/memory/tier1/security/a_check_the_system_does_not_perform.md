---
id: a_check_the_system_does_not_perform
title: "A screen that claims a security check it does not perform is worse than no check"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-07
tags: [ui, authz, assurance, design]
supersedes: []
source_ids: [a_ui_that_claims_a_security_check_it_does_not_perform_is_worse_than_one_with_no_, a_step_up_nonce_issued_to_a_valid_session_proves_recency_not_identity_and_check_]
---

## Claim
Do not display a verification step that adds no assurance. If a step-up prompt issues its token to any already-authenticated session with no second factor, it proves recency at most, never identity - and it buys false confidence from reviewers, auditors, and users.

## Why
The purpose of a visible check is to change what a reader believes. If the underlying mechanism does not constrain anything, the belief is unearned and the control is counted as present in every later risk assessment, which actively prevents the real control from being built. A system with no check is at least honestly described.

## Apply when
- Designing a confirmation, re-authentication, or step-up flow
- Reviewing a control that is cited in an audit or a risk register
- A prompt says "verify it is you" and the server does not check anything new
- Deciding between a weak control and no control

## Evidence
Measured: a confirmation prompt said "verify it is you" and then "verified for 4:58" after a single click. The endpoint issued its token to any valid session - no password, no one-time code, no identity provider round trip. It proved only that the session was active at that moment, and it was removed at the source rather than relabelled.
