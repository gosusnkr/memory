---
id: search_the_brain_before_you_act
title: "Search the brain before acting in a domain it covers"
kind: prompt
tier: 0
topic: policy
status: active
measured_on: 2026-11-02
tags: [retrieval, memory, harness]
supersedes: []
source_ids: [a_digest_is_a_sample_not_the_memory]
---

## Claim
Before starting work on testing, deployment, data migration, API design, security, diagnosis,
observability, reliability, review or delegation, run one topic search over the installed brain
and read what comes back. Check how many entries the search returned: zero means the query or
the store was wrong, not that the brain is silent on the subject.

In Prime Agent the call is `rlm.harness.search("<topic terms>", limit=10, global_=True)`, or
`rlm.get_harness_state(global_=True)` to read an entry in full. The `global_=True` is required
there: the brain installs into the global scope while the search defaults to the session-local
one, so omitting it returns nothing and looks like an empty brain. Other harnesses expose this
differently; the rule is the search, not the spelling.

## Why
A harness shows only a few entries per kind in its digest, chosen by matching the wording of
the recent conversation. That helps when the task happens to share vocabulary with an entry,
and does nothing when it does not: an entry titled for one domain stays invisible to a task
that names the same idea differently. Measured on Prime Agent 0.10.2 with 110 memories
installed, a digest carried three memory entries and a count of the rest. The other entries are
present and retrievable, but only an explicit search reaches them, so an unprompted agent
repeats the mistake the brain already records.

## Apply when
- beginning a task in any topic the brain has entries for
- about to assert that something is verified, safe, idempotent or complete
- a step failed once and is about to be retried a different way
- writing a guard, a migration, a retry, a timeout or a release step

## Evidence
Measured 2026-11-02 on prime-agent 0.10.2: a subagent spawned with 110 global memories and 4
prompt notes installed received a digest listing 3 entries per kind, ordered by path then
title, plus "+107 more memory entries". Entry bodies were reachable only through an explicit
`rlm.harness.search` or `rlm.get_harness_state` call.

## Anti-pattern
Treating the digest as the whole memory, and concluding the brain holds nothing relevant
because the three visible lines are not relevant.
