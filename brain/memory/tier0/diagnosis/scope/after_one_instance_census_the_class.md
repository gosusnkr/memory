---
id: after_one_instance_census_the_class
title: "One instance is a sample: census the class before you call it fixed"
kind: memory
tier: 0
topic: diagnosis/scope
status: active
measured_on: 2026-10-09
tags: [diagnosis, census, scope, remediation]
supersedes: []
source_ids: [a_fix_is_only_shipped_on_the_paths_you_tested_it_on_an_instrument_installed_on_o, a_guard_can_be_wrong_in_three_independent_ways_at_once_fixing_the_top_layer_expo, before_convicting_on_a_signature_enumerate_every_other_writer_that_could_produce, fixing_one_widget_does_not_fix_the_defect_class_on_the_same_screen, when_you_find_a_comment_naming_a_defect_search_its_neighbours_for_the_same_defec, when_you_harden_one_call_enumerate_every_sibling_that_shares_the_client_i_fixed_]
---

## Claim
When you find a defect, enumerate every sibling that could carry it — other callers of the same client, other writers to the same store, other surfaces rendering the same value — and report how many you checked. A fix is only shipped on the paths you exercised it on. Before blaming one producer for a signature, list every producer that could create the same signature.

## Why
Defects are usually produced by a shared pattern, a shared helper or a shared habit, so the instance you noticed is a sample from a population. Fixing the sample removes the symptom you could see and leaves the rest silent, which is worse than before because the investigation is now closed. A signature is evidence of a shape, not of an author, so conviction without an enumeration of alternative sources is a guess.

## Apply when
- a defect has been found and a fix is being prepared
- hardening one call, route or write path
- a comment or test already names the defect somewhere
- attributing an artefact to one producer by its shape
- reporting coverage of a remediation

## Evidence
An agent hardened two calls on a client class with explicit timeouts and retries, and even wrote the sentence 'the lesson was applied to one call'. It never enumerated the other methods on the same class; one of them used the ten-second default with no retry and no override, and a colleague's live experiment found it. In another session, one comment naming a defect led to three unfenced instances of the same defect in neighbouring code in a single day.

## Anti-pattern
Declaring a class fixed after repairing the instance that was reported.
