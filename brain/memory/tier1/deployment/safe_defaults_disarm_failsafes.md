---
id: safe_defaults_disarm_failsafes
title: "A permissive default on a protective parameter disarms the protection"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-02
tags: [configuration, flags, fail-safe, defaults]
supersedes: []
source_ids: [safe_default_on_a_failsafe_parameter_disarms_the_failsafe, fail_safe_config_defaults_make_enforce_flips_silent_no_ops_enforce_the_mode_valu, when_a_permissive_default_may_stay_the_satisfiability_test]
---

## Claim
When a protective behaviour is controlled by a value with a permissive default, any failure to pass it - a typo, an unsubstituted template, a caller that does not know about it - silently returns the system to the unprotected state. Validate the value at startup, refuse unrecognised values, and confirm the mode after deployment.

## Why
A default is applied exactly when something went wrong upstream, which is the moment you most need the strict behaviour. Because the default is valid, boot succeeds, the rule is "implemented", the policy says it is enabled, and evidence is being persisted - while the value carrying the protection was never set. There is no error anywhere to look for.

## Apply when
- Introducing an enforce/warn mode or a protective threshold
- Flipping a protective setting from warn to enforce
- A protective rule is enabled in policy and has never fired
- Reviewing configuration resolution that falls back on unknown input

## Evidence
Measured three times in three subsystems. A boot validator mapped any unrecognised value, including a literal unsubstituted template placeholder, onto warn mode; the owner flipped the setting to enforce and nothing changed, with no error. The adopted rule was to fail startup on an unrecognised mode value and to read the resolved mode back from the running process after deployment.
