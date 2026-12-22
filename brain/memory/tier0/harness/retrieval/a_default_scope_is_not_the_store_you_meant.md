---
id: a_default_scope_is_not_the_store_you_meant
title: "A retrieval call with a default scope may be searching an empty store"
kind: memory
tier: 0
topic: harness/retrieval
status: active
measured_on: 2026-11-02
tags: [retrieval, memory, defaults, testing]
supersedes: []
source_ids: []
---

## Claim
When an instruction tells an agent to look something up, run the exact call yourself and count
the rows it returns. A lookup API with a scope, namespace, tier or profile argument usually
defaults to the narrow one, while the content was installed in the wide one, so the documented
call succeeds and finds nothing.

## Why
An empty result is indistinguishable from a store with nothing relevant in it. The caller
reports no error, the instruction looks followed, and a capable agent simply answers from its
own knowledge, which is often good enough to hide the failure completely. The defect therefore
survives every check that stops at "the instruction was obeyed", and it is only visible to a
check that reads what the lookup returned. Comparing the same query in both scopes separates
"nothing matched" from "wrong store" in one step.

## Apply when
- writing an instruction that tells anyone to search, fetch or load something
- a retrieval-backed answer looks plausible but cites nothing
- an API exposes scope, namespace, environment or tier as an optional argument
- installing content in one place and reading it from another

## Evidence
Measured 2026-11-02: a standing rule told agents to call a memory search without its scope
argument. An agent followed the rule exactly and the call returned zero rows, because the
search defaults to the session-local scope while the content was installed globally. The same
query with the scope argument returned eight entries, several directly on the task. The agent
answered well from its own knowledge, so nothing in the transcript looked wrong.

## Anti-pattern
Checking that an instruction was followed, without checking what it returned.
