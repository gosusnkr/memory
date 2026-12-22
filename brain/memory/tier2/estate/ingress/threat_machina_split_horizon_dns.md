---
id: threat_machina_split_horizon_dns
title: "The hostnames resolve on the analyst VLAN, not on the server itself"
kind: memory
tier: 2
topic: estate/ingress
status: active
measured_on: 2026-11-09
tags: [dns, ingress, tls, diagnosis]
supersedes: []
source_ids: [tm-dns-mappings-and-opencti-base-url]
---

## Claim
`tip.aldar.com` and `tip01.aldar.com` resolve to `10.106.176.6` from the analyst VLAN, but
`getent hosts tip.aldar.com` on the server still returns the public Akamai address, because
the split-horizon view was applied to the client resolver and not to this host. That is
expected. To test the ingress from the server, force resolution:
`curl -sk --resolve tip.aldar.com:443:10.106.176.6 https://tip.aldar.com/_status`.

## Why
The server resolves through a different path than the analyst workstations, so a lookup here
samples the public view. An agent that tests from the server without `--resolve` measures a
host it does not own, and reports a working deployment as broken. `/_status` exists precisely
for this: it needs no credentials and returns only when DNS, routing, the network security
group, TLS and the proxy are all correct, so it separates an access problem from a login
problem in one request.

## Apply when
- a user reports that a hostname does not load
- verifying the ingress from a shell on the server
- a lookup on this host disagrees with what a browser on the VLAN shows
- choosing the first diagnostic for any access report

## Evidence
Measured 2026-11-09: both names loaded in a browser from the analyst VLAN, while `getent
hosts` on the server returned the public address. `curl --resolve` against 10.106.176.6
returned `/_status` for both names.

## Anti-pattern
Concluding that DNS is broken from a lookup taken on the wrong side of a split-horizon view.
