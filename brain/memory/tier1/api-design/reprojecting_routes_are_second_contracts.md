---
id: reprojecting_routes_are_second_contracts
title: "A route that re-projects a payload field by field is a second, silent contract"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-07
tags: [api, contracts, duplication, consistency]
supersedes: []
source_ids: [a_route_that_reprojects_a_payload_is_a_second_silent_contract, derived_properties_belong_in_the_shared_helper_not_per_route, a_fix_lands_where_the_reader_looks_not_where_the_data_is_correct_find_the_surfac]
---

## Claim
If a response is assembled by copying fields out of a shared structure, that copy is a second contract that nobody versions, tests, or updates. Add the field once in the shared builder and let every route serve the same object, or accept that each projection needs its own test.

## Why
A field-by-field projection encodes a snapshot of the payload at the time it was written. Adding a field to the producer changes one surface and leaves every projection behind, and because the projection returns a valid response, the omission appears as a missing or null value rather than an error. Consumers then read two different answers for the same entity and cannot tell which is authoritative.

## Apply when
- Adding a field to a response that more than one route serves
- Two endpoints disagree about the same entity
- A change is deployed and a downstream consumer still reports the old shape
- Reviewing a handler that builds its response dict literally

## Evidence
Measured: new fields were added to a shared status builder, proved by tests and deployed, and the consumer still reported the field missing - a second route re-projected the payload field by field and had never been updated. In the same system, one dependency finding read through two endpoints returned different grouping and location values, because the derived properties were computed per route instead of in the shared helper.
