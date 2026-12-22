---
id: reading_code_is_a_hypothesis
title: A count obtained by reading or grepping is a hypothesis; only an executed check measures it
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-13
tags: [evidence, grep, census, call-sites]
supersedes: []
source_ids: [a_census_that_trips_you_is_answered_not_bumped_reword_the_mentions_and_teach_it_, a_count_of_callers_obtained_by_reading_is_a_hypothesis, a_count_of_callers_obtained_by_reading_is_a_hypothesis_only_a_guard_parametrised, a_word_boundary_does_not_exist_inside_an_identifier_grep_w_cannot_prove_a_functi, count_the_writers_before_you_claim_a_rule_is_enforced_grep_the_storage_call_not_, guard_the_callers_of_the_storage_function_not_the_agreement_between_the_writers_, word_boundary_does_not_exist_inside_an_identifier]
---

## Claim
Treat any population you assembled by reading, searching or remembering as a hypothesis. Measure it with a check that enumerates the whole space mechanically — every file in the tree, every caller of the function — not a curated list you wrote. Word-based searches cannot establish absence, because identifiers have no word boundaries inside them and names appear in prose, comments and superset identifiers.

## Why
A curated list cannot contain the item you did not know about, and the item you missed is disproportionately the one that matters, because familiar call sites are the ones you already looked at. Searches that match text match mentions as well as uses, so the same tool produces both false negatives (a name embedded in a longer identifier or reached through a helper) and false positives (a comment or doc that merely talks about it). Only an executed enumeration over the full space turns the claim into a measurement.

## Apply when
- claiming a function is dead, unused, or has N callers
- claiming a rule is enforced on every write path
- sizing the blast radius of a change
- a search returned a tidy number that matches your expectation
- a mechanical census trips and you are tempted to raise its allowed count

## Evidence
An agent grepped a directory and counted three re-derivations of a release gate; while routing them through one function it found a fourth, and that fourth was the one a deployment pipeline consulted. In a separate case a rule believed to be enforced was guarded only on the routes the author knew; counting callers of the underlying storage function found another writer, which was the path the real incident had come through. A `grep -w` over identifiers was published as proof that a function was dead and had to be retracted five minutes later.

## Anti-pattern
Raising the allowed number in a census because it tripped, instead of answering why it tripped.
