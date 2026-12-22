---
id: bound_payloads_at_the_producer
title: "Bound a large payload at the producer, and say in the payload that it is bounded"
kind: memory
tier: 1
topic: api-design
status: active
measured_on: 2026-10-14
tags: [payloads, limits, api, observability]
supersedes: []
source_ids: [bound_the_payload_at_the_producer_census_the_call_sites_not_the_mentions_enginee, qanas_ado397_poll_route_7mib_vs_1mib_maxbody, qanas_ado397_poll_route_bounded_contract]
---

## Claim
When a response can grow without limit, cap it where it is produced, not in each client. Ship a bounded default with an explicit opt-in for the full object, and include a field that states what was omitted and why. Then census the real call sites rather than counting mentions in the source.

## Why
Client-side caps turn a producer problem into N independent failures with different thresholds, and each client discovers the limit separately, usually in production. A bound at the producer is one decision with one documented meaning. Without an explicit omission notice, a truncated response is indistinguishable from a small one, so consumers compute over a fragment and believe they have the whole.

## Apply when
- A response embeds raw input, logs, or a nested collection of unbounded size
- A client reports a size or parse failure on some records only
- A status or polling endpoint returns more than a few kilobytes
- Deciding where to enforce a size limit

## Evidence
Measured: a status polling endpoint returned 7.99 MB for one record because it embedded the whole ingest payload, while the pipeline client that polled it capped bodies at 1 MB; 28% of live records were over the client cap. The fix bounded the payload at the producer, kept the client limit unchanged, and added a worded notice naming what had been omitted. A naive source grep for route names undercounted the callers; the honest count came from enumerating real call sites.
