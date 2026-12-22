---
id: a_default_page_is_not_an_answer
title: "A default page is not a population: label every aggregate with its denominator"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-07
tags: [paging, measurement, api, statistics]
supersedes: []
source_ids: [a_default_page_is_not_an_answer_histograms_over_page_1_look_like_measurements, qanas_findings_api_paginates_50_page1_histograms, a_capped_list_length_reported_as_a_count_is_a_confident_wrong_number_check_the_l, a_bulk_field_with_readers_is_paged_not_omitted_and_the_page_must_say_it_is_a_pag]
---

## Claim
Any statistic computed from a list endpoint must state how many rows the endpoint returned and whether that is all of them. Default page sizes and silent caps turn a histogram over page one into a confident measurement of the wrong population. A field that is capped must publish the cap, and a bulk field with readers should be paged explicitly rather than omitted.

## Why
List endpoints answer a different question from the one the reader asks: "the first N matching rows" instead of "all matching rows". The response is complete and valid at its own level, so nothing signals truncation. A derived count built on it is wrong in a direction that depends on sort order, which means it is also stable across repeats and looks reproducible.

## Apply when
- Computing a count, histogram, or rate from a list endpoint
- A count matches a round number such as 50, 100, or 500
- Designing a response that caps an embedded list
- Comparing two reads taken with different page sizes

## Evidence
Measured: an engine comparison was computed over the 50 rows of a default page and reported one engine as non-deterministic on identical code; the full set showed the opposite. A detail route published a count field that was itself capped at the page size, so a record with hundreds of occurrences reported exactly the cap. A later design rule was that a bulk field with real readers must be paged with an explicit page marker, never silently truncated.

## Anti-pattern
Printing `len(items)` from one request as a total.
