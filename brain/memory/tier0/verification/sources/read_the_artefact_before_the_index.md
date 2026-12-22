---
id: read_the_artefact_before_the_index
title: Read the artefact itself before you query any system that describes it
kind: memory
tier: 0
topic: verification/sources
status: active
measured_on: 2026-10-09
tags: [verification, provenance, sources, metadata]
supersedes: []
source_ids: [put_the_identifying_fact_in_the_artefact_not_in_a_system_that_manages_it, put_the_identifying_fact_inside_the_artefact_not_in_a_system_that_manages_it, read_the_artefact_before_you_query_the_index_writing_the_fact_inside_is_necessar, read_what_the_file_says_about_itself_first_but_a_file_also_states_targets_not_on, self_describing_artefacts_are_necessary_and_not_sufficient_read_the_artefact_bef]
---

## Claim
Put the identifying facts inside the artefact — author, full timestamp, version, scope — and when you want those facts, read the artefact first. Treat external metadata (index entries, commit dates, directory listings, session windows) as a second-best source for questions the artefact already answers about itself. Self-description is necessary, not sufficient: it only helps if readers actually read it.

## Why
External metadata describes handling, not content: it records when something was committed, copied or touched, which is often not when it was made or what it asserts. The two sources disagree exactly when it matters, and the external one looks authoritative because it comes from a system. Teams that adopt self-describing artefacts still reach for the index out of habit, which is why the reading rule has to be stated separately from the writing rule.

## Apply when
- dating, attributing or scoping a document or result
- metadata and content disagree
- an artefact may have been moved, copied or re-committed
- writing a file others will have to date or attribute later
- an index, catalogue or tracking system is the convenient source

## Evidence
Six agents independently derived the rule that an artefact should carry its author and full timestamp in its own first line, because metadata can be rewritten. Three of them then dated a file from external metadata, and it was the one document in the directory that already carried its own date and version.

## Anti-pattern
Writing the fact inside the artefact and then still trusting the index.
