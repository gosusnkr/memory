---
id: threat_machina_host_port_map
title: "The Threat Machina host already has occupied ports and no proxy"
kind: memory
tier: 2
topic: estate/ingress
status: superseded
measured_on: 2026-10-13
tags: [ingress, ports, hosts, docker]
supersedes: []
source_ids: []
---

## Claim
On `vm-cso-misp-prod-un-001` the only host listener is sshd on 22, there is no `nginx`,
`caddy` or `certbot` installed, and ports 8000 and 8080 belong to the Cortex TIP containers,
which must not be disturbed. A single ingress must therefore run as a container, and it is the
only thing permitted to publish a host port.

## Why
Port choices made without reading the host collide with a running service, and a collision on
8000 or 8080 takes down a system this project does not own. The control-plane API on 4000 and
its Postgres on 5432 are deliberately unpublished and reachable only on the internal Docker
network, so any proxy must join those networks and address services by container name rather
than by host port.

## Apply when
- allocating a port on this host
- adding a service that needs to be reachable from outside
- deciding whether a new component publishes a port or joins an internal network

## Evidence
Measured 2026-10-13: 22 sshd; 8000 `cortex-tip-cortexai-agent-1`; 8080
`cortex-tip-cortexai-workbench-1`; 8081 `threat-machina-opencti-opencti-1`; 9000/9001 minio;
5672 rabbitmq; 4000 and 5432 declared but unpublished. Recorded in
`docs/phase1/ingress-design.md` and `docs/phase0/port-allocation.md`.

## Anti-pattern
Picking a "probably free" port and discovering the clash when the other team's service
restarts.
