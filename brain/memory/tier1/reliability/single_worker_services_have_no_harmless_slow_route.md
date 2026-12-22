---
id: single_worker_services_have_no_harmless_slow_route
title: "On a single-worker, blocking service every slow route is a full outage"
kind: memory
tier: 1
topic: reliability
status: active
measured_on: 2026-10-09
tags: [concurrency, latency, architecture, availability]
supersedes: []
source_ids: [one_gunicorn_worker_gevent_sqlite_any_slow_route_is_a_full_outage_and_patched_is, a_slow_endpoint_on_a_single_worker_service_is_not_a_slow_page_it_stops_the_produ]
---

## Claim
If a service runs one worker and the slow work holds the thread or the database, then one expensive endpoint stops everything, including health checks. Measure latency per endpoint under concurrency, not alone, and treat any unbounded query as an availability risk rather than a page-speed issue.

## Why
With one worker, the request queue is the only form of concurrency, so all latency is additive and shared. Cooperative concurrency does not help when the blocking call holds the interpreter or a serialised database. The symptom presents as several unrelated endpoints being slow at once, which sends the investigation towards infrastructure instead of towards the one expensive query.

## Apply when
- Diagnosing "the whole product is slow" rather than one page
- Sizing workers for a service with long-running endpoints
- Adding an aggregate or report endpoint to an existing service
- Deciding whether a latency item is cosmetic

## Evidence
Measured on an idle server: one aggregate endpoint took 87.0 s, and while it was in flight four unrelated requests each took about 83.6 s and all returned within 0.02 s of each other at the moment it finished. An unrelated status endpoint went from 0.029 s to 82.040 s. A cache placed in front of the slow route bounded repeat calls but did not stop the first caller from blocking the service.
