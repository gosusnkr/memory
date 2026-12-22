---
id: a_digest_is_a_sample_not_the_memory
title: "A harness digest samples the memory, it does not contain it"
kind: memory
tier: 0
topic: harness/retrieval
status: active
measured_on: 2026-11-02
tags: [harness, memory, retrieval]
supersedes: []
source_ids: []
---

## Claim
Find out how a harness selects the entries it shows at prompt time before sizing a memory store
or judging its token cost. Measure the cap, and measure what decides the order. An order that
looks alphabetical may be the tie-break that applies when nothing scores, not the rule.

## Why
A digest that lists a fixed number of entries per kind turns the token-cost question upside
down. Cost stops scaling with the store, so a large store is affordable, but visibility stops
scaling too, so most entries are unread unless something retrieves them. The selection rule
then decides what is read at all. Measuring it on a short or generic conversation is the trap:
with no query terms to score, a relevance ranker falls back to a stable sort, and the fallback
is easily mistaken for the mechanism. The difference matters, because a relevance ranker
rewards entries whose wording matches the task, while an alphabetical list rewards whatever
sorts first.

## Apply when
- estimating the prompt cost of a memory or context store
- deciding how many entries a store should hold
- a memory is installed and confirmed on disk but the agent behaves as if it is absent
- choosing ids, paths or titles that affect display order

## Evidence
Measured 2026-11-02 on prime-agent 0.10.2: with 110 memory entries installed globally, a fresh
subagent's state block listed exactly 3 entries per kind plus a count of the remainder, in path
then title order, costing roughly 400 tokens rather than the 7600 estimated from the full
store. Reading the implementation afterwards corrected the ordering claim: entries are scored
by weighted term overlap against the goal and the newest few messages, discounted by document
frequency, and path-then-title is only the tie-break used when no term scores. The first
measurement had produced no matching terms, so it saw the fallback and nothing else.

## Anti-pattern
Generalising one observation of a fallback into the rule, then writing it down as measured.
