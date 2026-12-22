---
id: error_shape_changes_have_string_consumers
title: "Before changing an error shape or a field position, find the consumers that parse it"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-08
tags: [contracts, refactoring, consumers, compatibility]
supersedes: []
source_ids: [before_unifying_an_error_envelope_grep_the_frontend_for_string_consumers_of_that, a_move_is_not_a_no_op_if_something_parses_by_position_and_a_shortening_is_not_a_, a_field_can_be_asserted_26_times_and_still_have_nothing_validating_its_producer]
---

## Claim
Error bodies, status vocabularies, and field order are parsed by code you did not write. Before unifying or tidying them, search consumers for the literal strings and positions they depend on. A move is not a no-op if something parses by position, and a shortening is not a no-op if something matches an exact substring.

## Why
Presentation details become interfaces as soon as anyone branches on them. Consumers often match on a message fragment because no structured code existed, so the "cosmetic" change silently flips their behaviour. The change passes review as formatting, and the break surfaces in a different component with no obvious link back.

## Apply when
- Unifying inconsistent error envelopes or status strings
- Renaming, reordering, or shortening fields in an emitted record
- Changing human-readable text that other code may match on
- Reviewing a pull request described as cosmetic

## Evidence
Measured: three authentication gates returned three different bodies for the same rejected credential, so clients could not distinguish "wrong credential type here" from "credential expired". Unifying them required first searching the front-end for consumers of the old keys and strings. In separate changes, a reordering broke a consumer that read by position and a shortened message broke a consumer that asserted an exact substring.
