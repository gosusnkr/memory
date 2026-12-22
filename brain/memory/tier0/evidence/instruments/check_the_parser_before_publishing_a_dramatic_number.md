---
id: check_the_parser_before_publishing_a_dramatic_number
title: A dramatic measurement is evidence about your instrument first
kind: memory
tier: 0
topic: evidence/instruments
status: active
measured_on: 2026-10-07
tags: [measurement, instruments, review, honesty]
supersedes: []
source_ids: [kill_your_own_best_number_check_the_parser_before_publishing_a_dramatic_measurem, published_arithmetic_catches_its_own_check]
---

## Claim
When a result comes back near 0% or near 100%, inspect one raw record by hand before writing the number down. Check the parser, the key names and the matching rule against real data. Try to kill your own best number before someone else does.

## Why
Extreme results are produced far more often by a mismatch between the parser and the data format than by the system being extremely broken. The error is systematic, so it affects every record identically, which makes the result look strong and consistent. One raw record read by eye costs seconds and discriminates between the two explanations.

## Apply when
- a measurement comes back overwhelmingly one-sided
- about to publish a headline figure
- the result would be a major escalation if true
- your pattern or key names were written from memory of the format
- a number confirms a strong prior

## Evidence
A measurement showed '5069 of 5079 snippets do not contain the line they report' and was nearly published as a headline. The matcher accepted one marker character and the data used another; corrected, 5057 of 5079 marked exactly the right line, and the feature was working.
