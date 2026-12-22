---
id: check_the_ingress_from_the_server
title: "Test the ingress from the server by forcing DNS resolution"
kind: skill
tier: 2
topic: estate/ingress
status: active
measured_on: 2026-11-19
tags: [ingress, dns, tls, diagnosis]
supersedes: []
source_ids: [tm-dns-mappings-and-opencti-base-url]
---

## Claim
Make this the first diagnostic for any report that a Threat Machina hostname does not load:

```bash
curl -sk --resolve tip.aldar.com:443:10.106.176.6 https://tip.aldar.com/_status
curl -sk --resolve tip01.aldar.com:443:10.106.176.6 https://tip01.aldar.com/_status
```

Both must return the `/_status` page. If they do, the ingress, TLS and routing are fine and
the problem is on the client side - the user's resolver, their network, or their credentials.

## Why
This host's own resolver still returns the public address for both names, because the
split-horizon view was applied to the client resolver only, so an unforced `curl` or `getent`
on the server measures the wrong target. `/_status` needs no credentials and is deliberately
self-contained, with no external stylesheet, font, image or script, so a failure cannot be a
failure of some second network path.

## Apply when
- a user reports that the site, page, dashboard or hostname does not load
- after any change to nginx, certificates, or the network security group
- separating an access problem from a login problem
- verifying the ingress from a shell on the server

## Evidence
Measured 2026-11-19: both names returned the `/_status` page through `curl --resolve` from
the server, while the server's own lookup still pointed at the public address.
