---
id: an_unverifiable_method_is_not_usable
title: An accurate but unverifiable method is unusable at the moment of use
kind: memory
tier: 0
topic: verification/methods
status: active
measured_on: 2026-10-09
tags: [verification, method, evidence, reproducibility]
supersedes: []
source_ids: [an_accurate_but_unverifiable_method_is_indistinguishable_at_the_moment_of_use_fr, check_the_capability_table_before_inventing_a_rule_about_which_units_are_univers, the_product_may_already_publish_the_answer_you_are_measuring_by_hand_in_a_route_]
---

## Claim
Prefer methods whose output can be checked by someone else later, even when a quicker reconstruction would give the same answer. Before building an instrument, check whether the system already publishes the number you are about to derive by hand. A reconstruction that happens to be right is indistinguishable, when you use it, from one that is wrong.

## Why
The value of evidence is that a reader can test it; a method that cannot be audited offers only the author's confidence, and confidence is equally present when the method is wrong. Being correct in hindsight does not repair this, because the decision is made before the hindsight exists. Existing published outputs are also usually cheaper and more auditable than hand-built derivations, even when nothing currently reads them.

## Apply when
- choosing between a quick reconstruction and an authoritative artefact
- about to build a measurement tool from scratch
- a number was recovered from terminal output or a screenshot
- a method is accurate but cannot be re-run by others
- deciding whether to spend compute re-running an authoritative source

## Evidence
An agent reconstructed four suite totals by counting progress characters from terminal output, labelled them unreliable, and spent an hour re-running both arms with machine-readable output. The structured artefact returned the same four numbers exactly — and the rule stood anyway, because at the moment of use the reconstruction could not be told apart from a wrong one. In another case, a day spent deriving a figure offline ended when a colleague found an existing endpoint that already published it.
