---
id: read_gates_must_match_write_gates
title: "A read gate weaker than the write gate on the same credential is the defect"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-12
tags: [authz, api, credentials, review]
supersedes: []
source_ids: [compare_the_get_gate_with_the_put_gate_on_the_same_path_a_config_read_can_publis, remove_a_capability_only_when_you_can_enumerate_its_callers_and_a_read_gate_weak]
---

## Claim
When auditing access control, compare the read and write paths that touch the same object. A configuration read that returns a stored credential hands the caller the write capability regardless of how well the write path is guarded. Before removing a capability to close such a gap, enumerate its callers.

## Why
Access control is usually designed around the dangerous-looking verb, so the read path inherits a weaker decorator "because it only reads". But if the object contains a credential, a URL with an embedded token, or any other capability, reading it is equivalent to holding it. The asymmetry is invisible in a per-route review and visible only when the two gates are compared on the same path.

## Apply when
- Auditing authorization on an endpoint family
- A response contains a secret, webhook URL, or connection string
- Deciding to fix the reported gate or the exposure itself
- Removing or narrowing an existing capability

## Evidence
Measured by reading source: a configuration-read endpoint was guarded only by a generic authentication decorator and returned a record containing an incoming-webhook URL - a write capability for the notification channel - while the corresponding write endpoint required a stronger role. The report had been "a non-admin can read the key"; fixing the gate alone would have left the capability in the response.
