---
id: retract_claims_from_the_tree_not_only_from_the_conversation
title: "A wrong comment or docstring issues instructions: retract claims everywhere they are written"
kind: memory
tier: 1
topic: review
status: active
measured_on: 2026-10-08
tags: [comments, documentation, retraction, maintenance]
supersedes: []
source_ids: [a_wrong_comment_issues_an_instruction_when_you_retract_a_claim_grep_the_tree_for, a_green_test_can_pin_a_false_claim_rewrite_and_rename_it_because_the_name_is_whe]
---

## Claim
When you discover a claim you made is wrong, search the code, comments, docstrings, and test names for it as well as the message where you said it. A comment states a fact to every future reader with the authority of the codebase, and a test name is where an assumption hides when the body is rewritten.

## Why
Comments and test names are read as settled knowledge and are not re-verified. They outlive the conversation that produced them and the commit message that explained them. A rewritten test that keeps its old name is the worst case: it now asserts something different while advertising the original claim.

## Apply when
- Retracting a claim you previously published
- Rewriting the body of an existing test
- Removing a constant or behaviour that comments explain
- Reviewing a change that leaves explanatory text untouched

## Evidence
Measured: a claim retracted in conversation also existed in two persisted places written by the same author - a docstring and an inline comment - where it continued to instruct readers. A separate case found a green test pinning a false claim; the rule adopted was to rename as well as rewrite it, because the name carried the assumption.
