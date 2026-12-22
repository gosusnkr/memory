---
id: refusals_need_a_performable_remedy
title: "A refusal must name a remedy the caller can actually perform"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-08
tags: [errors, usability, contracts, guards]
supersedes: []
source_ids: [defect_class_a_correct_refusal_with_a_remedy_the_caller_cannot_perform, a_guard_parameter_no_caller_can_supply_is_a_permanent_refusal_grep_for_the_keywo]
---

## Claim
When an endpoint or a guard refuses, check that the remedy it names is expressible by every surface that can reach it. A required parameter no caller can supply is a permanent refusal, and a correct error message that asks for an impossible input is a defect, not good hygiene.

## Why
Error messages are written against the richest client and then inherited by thinner ones. If the disambiguating field is absent from a tool schema, a form, or an older client, the refusal is unconditional for those callers, and it looks like correct validation from the server side - the logs show a clean 4xx with a helpful message. The failure is only visible from the caller's side.

## Apply when
- Adding a required or disambiguating parameter to an existing operation
- Writing an error message that tells the caller what to send instead
- A guard's branch appears never to be satisfied in production
- An operation is exposed through more than one interface

## Evidence
Measured: two interfaces refused an ambiguous request with a message telling the caller to re-send with one of two identifying fields; the tool schema of one interface exposed neither, so the operation was unreachable through it. In another system 1,977 of 2,504 learned patterns were permanently inert because the confirmation path required a parameter that no production caller passed - a repository-wide search for the keyword separated production callers from tests and showed there were none.
