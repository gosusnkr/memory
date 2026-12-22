---
id: threat_machina_host_services_2026_11
title: "What listens on the Threat Machina host, and on which address"
kind: memory
tier: 2
topic: estate/ingress
status: active
measured_on: 2026-11-19
tags: [ingress, ports, hosts, docker]
supersedes: [threat_machina_host_port_map]
source_ids: [tm-port-inventory, tm-ingress-exposure-rule-and-no-mcp]
---

## Claim
On `vm-cso-misp-prod-un-001` only sshd listens on `0.0.0.0`. Everything else binds either the
VLAN address `10.106.176.6` (ingress 80 and 443, OpenCTI 8081, Agent of Empires 8090) or
loopback (Infisical 8082, MinIO 9000-9001, RabbitMQ 5672). The control-plane API on 4000 and
its Postgres on 5432 are declared but unpublished. New services join an internal network; the
ingress container is the one thing that should gain a public-facing host port.

## Why
A service that binds `0.0.0.0` on this host is reachable from every network the VM touches,
and the VM has no public address only by current network design, not by its own configuration.
Binding the VLAN address keeps the exposure decision in one place. The control plane is
unpublished on purpose: reaching it means joining its Docker network and addressing containers
by name, which is also why the test suite must run inside that network.

## Apply when
- allocating a port on this host
- adding a service that must be reachable from the analyst VLAN
- checking whether something is exposed more widely than intended
- a port that documentation calls free turns out to be taken

## Evidence
Measured 2026-11-19 with `sudo ss -tlnp` and `docker ps`: 22 sshd on `0.0.0.0`; 80 and 443
`threat-machina-ingress`; 8081 OpenCTI; 8090 the `aoe` process; 8082, 9000, 9001 and 5672 on
127.0.0.1; 4000 and 5432 exposed only inside `threat-machina-control_default`. The Cortex TIP
stack that previously held 8000 and 8080 is stopped, so those ports are now free.

## Anti-pattern
Publishing a new port on `0.0.0.0` because that is the compose default.
