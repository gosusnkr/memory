---
id: absent_key_is_not_null
title: "An absent key and a recorded null are different defects: probe for the key"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-08
tags: [api, "null", diagnosis, contracts]
supersedes: []
source_ids: [an_absent_json_key_and_a_recorded_null_are_different_defects_probe_key_in_body_n, a_list_route_that_drops_a_field_it_declares_will_hand_a_careful_reader_a_confide, a_read_route_that_omits_a_column_is_read_as_a_column_that_is_null, three_structural_nulls_and_one_transient_null_look_identical_a_four_column_paylo]
---

## Claim
When a value reads as missing, determine whether the key is absent from the payload, present with a null value, or dropped by the route that served it. Probe membership (`key in body`) rather than `get(key)`, and read the detail route before naming a column empty.

## Why
`get()` maps three distinct states - key absent, value null, value legitimately empty - onto one output, and each of them has a different cause: a projection that never included the key, a writer that stored nothing, a reader that selected the wrong column. Choosing a fix from the collapsed view means fixing the wrong layer, and the symptom survives.

## Apply when
- A field reads as null and you are about to look for the writer
- A list endpoint and a detail endpoint disagree about a field
- Writing a client that distinguishes "not set" from "set to nothing"
- Before reporting that a column is empty across a whole data set

## Evidence
Measured: a report said a detail route returned a null field and called it a regression shipped 40 minutes earlier. Probing the payload for key membership rather than value showed the key was absent in both arms - an older, different defect. In the same system a published claim that a field was null for all 166 records came from a list route that dropped the field entirely; the detail route returned real values.
