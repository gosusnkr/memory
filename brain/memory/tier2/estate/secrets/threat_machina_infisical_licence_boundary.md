---
id: threat_machina_infisical_licence_boundary
title: "Unlicensed Infisical never writes audit logs"
kind: memory
tier: 2
topic: estate/secrets
status: active
measured_on: 2026-11-02
tags: [infisical, licensing, audit, secrets]
supersedes: []
source_ids: [threat_machina_opencti_licence_boundary_and_retracted_claims]
---

## Claim
The Infisical instance on this host is unlicensed, and in that state audit logs are never
written - not hidden in the interface, not retained briefly, not written at all. IP allowlists
and folder-level role-based access control are also paid features. Do not plan a control that
depends on any of them without a licence decision from the user, and do not describe Infisical
as closing the WP 1.5 credential gap, because it does not.

## Why
The licence gate sits on the write path, not on the view. An agent that checks the interface
and sees an empty audit view can conclude the feature works and is merely quiet, which turns a
missing control into an assumed one. The distinction matters because the audit log is the
evidence a secrets manager is supposed to produce; without it the deployment stores secrets
but proves nothing about their use.

## Apply when
- proposing Infisical as the answer to a credential-handling gap
- designing any control that relies on secret-access history
- reading an empty audit view and about to conclude the system is idle
- writing up what the secrets deployment currently guarantees

## Evidence
Measured 2026-11-02 against the running instance: audit log entries are written only with a
licence, and the unlicensed instance produced none for actions that should have been recorded.
IP allowlists and folder RBAC were confirmed as paid features in the same check.

## Anti-pattern
Reporting that a feature is enabled because its page loads.
