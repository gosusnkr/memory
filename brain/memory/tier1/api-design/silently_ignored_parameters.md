---
id: silently_ignored_parameters
title: "A parameter that is accepted and ignored is a silent wrong answer"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-07
tags: [api, contracts, validation, paging]
supersedes: []
source_ids: [api_that_silently_ignores_a_paging_parameter_manufactures_false_diffs, a_route_that_accepts_a_paging_parameter_it_ignores_is_a_silent_wrong_answer, qanas_ado336_scan_handler_ignores_unknown_keys, a_parsed_request_field_that_is_never_used_is_a_silent_contract_lie_qanas_ado_py_, a_silently_ignored_security_parameter_reports_a_false_pass_refuse_it_and_name_th, extra_allow_proves_a_field_arrives_never_that_it_is_stored_find_the_mapper_not_t]
---

## Claim
An endpoint that parses a parameter and never uses it tells the caller the request was honoured. Reject unknown or unsupported parameters explicitly, and make sure every documented field is read. The same applies to permissive request models: accepting a field proves only that it arrived, never that anything stored or acted on it.

## Why
Callers reason about results as if their filter, offset, cap, or scope were applied. When it is not, the response is plausible, well-formed and wrong, and the error surfaces much later as an inexplicable data difference. A silent ignore also removes the one moment where the mismatch is cheap to detect - the request itself.

## Apply when
- Designing or reviewing a handler that accepts optional parameters
- Two reads of the same data produce an unexplained difference
- A caller reports that a filter, cap, or scope has no effect
- Adding a field to a request model with permissive extra-field handling

## Evidence
Measured: a findings endpoint accepted an offset parameter, ignored it, and paged on different parameters, so an offset-based reader re-read page one forever and published a false diff of "12 items disappeared and 12 appeared". A list endpoint accepted an offset and returned the same first rows for every value. A gate endpoint documented and parsed a branch field whose value the body never read. Telemetry fields added to an ingest model with permissive extras were confirmed to arrive and were never stored, because the mapper that writes rows was never changed.

## Anti-pattern
Treating a 200 response as confirmation that a parameter took effect.
