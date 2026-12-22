---
id: probe_auth_with_a_junk_credential
title: "Probe an authentication edge with a junk credential, not with no credential"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-06
tags: [authz, testing, probing, apis]
supersedes: []
source_ids: [a_401_on_an_empty_header_proves_nothing_send_a_junk_credential_to_test_an_auth_e, bearer_is_not_jwt_auth_decorator_not_scope_causes_sibling_401, prefix_match_and_spa_catchall_make_status_codes_useless_as_existence_controls]
---

## Claim
An unauthenticated request proves only that something rejects empty input. To learn whether a route exists, which layer answers, and what it validates, send a syntactically valid but invalid credential and compare the response with one from a known-good credential on a sibling route. A difference in status, body wording, or headers names the layer that answered.

## Why
A missing credential is rejected by the outermost thing in the chain, which may be a proxy, a path prefix match, or a framework default, and the message can come from the application even when the application never ran. A junk credential advances to the component that actually validates, so the two probes discriminate between "no such route", "the gateway refused", and "the application refused".

## Apply when
- Testing whether an endpoint exists or is protected
- A 401 is being used as evidence that a path is live
- One route in a group rejects a credential that works elsewhere
- Mapping which layer enforces authentication

## Evidence
Measured: a request with no header returned 401 with the product's own wording, which reads like working authentication; the same request with an obviously fake token revealed a different answer and a different layer. In a related case one route rejected a credential that worked on its siblings - the cause was the decorator on that route accepting a different credential type, not the credential's scope.
