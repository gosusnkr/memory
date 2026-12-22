---
id: measure_which_layer_delivers_the_memory
title: "A memory store is only as strong as the layer that delivers it"
kind: memory
tier: 0
topic: harness/retrieval
status: active
measured_on: 2026-11-02
tags: [harness, memory, retrieval, prompts]
supersedes: []
source_ids: []
---

## Claim
Before trusting that stored knowledge will be used, find out which channel carries it into the
model's context, and test that channel with a canary: put a unique token in it and ask the
model to repeat the token back. Prefer a channel that is always present over one that is
selected, summarised or ranked.

## Why
Stores are usually judged by what they contain, but what matters is what arrives. The channels
differ enormously in strength. Text placed in the system prompt arrives whole, every session,
regardless of topic. Text delivered by a relevance-ranked summary arrives only when the task's
wording matches the entry's wording, truncated, and in competition with other entries for a
few slots. Both look identical from inside the store: the entry is present either way. A
canary separates them in one request, and it also catches the case where a documented channel
quietly does nothing, because a positive control proves the test itself works before any
conclusion is drawn.

## Apply when
- adding memory, rules or policy that an agent must follow
- a stored rule exists and is demonstrably ignored
- choosing between a project context file, a system prompt append and a memory entry
- a vendor documents a configuration file that appears to have no effect

## Evidence
Measured 2026-11-02 on prime-agent 0.10.2. A global context file reached the assembled system
prompt as its own layer and was confirmed present with an empty working directory. A command
line system prompt append returned its canary token verbatim. A documented append file in two
documented locations returned no token from either, while the same canary method succeeded
through the flag, which identified the file rather than the method as the unverified part.
The memory digest, by contrast, carried only three entries per kind, chosen by term overlap
with the recent conversation.

## Anti-pattern
Concluding that a channel is broken without first proving the test can detect a working one.
