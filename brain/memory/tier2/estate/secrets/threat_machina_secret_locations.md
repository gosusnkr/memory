---
id: threat_machina_secret_locations
title: "Where Threat Machina secrets live, and which ones are known to be exposed"
kind: memory
tier: 2
topic: estate/secrets
status: active
measured_on: 2026-11-03
tags: [secrets, credentials, rotation, repo]
supersedes: []
source_ids: [threat_machina_ado_pat_storage_and_persistence]
---

## Claim
Never write a secret value into the repository, a document, or a commit message - names only.
Real values live in `~/.env` (0600) and in `deploy/*/.env`; a plaintext summary the user asked
for sits outside the repository at `~/threat-machina-credentials.txt` (0600). Load them with
`set -a; . ~/.env; set +a` and redact when echoing a command. Four control-plane tokens -
`TM_CP_TOKEN_ADMIN`, `TM_CP_TOKEN_COLLECTOR`, `TM_CP_TOKEN_WORKER`,
`TM_PRODUCT_TOKEN_SOC_PORTAL` - were printed into an agent transcript when they were created
and are pending rotation by the user.

## Why
A transcript is an artefact that gets copied, summarised and stored, so a token that appeared
in one is compromised regardless of who read it. Rotation is a user decision here because
revoking a principal breaks live consumers, which is why these four are recorded as exposed
rather than quietly reissued. Keeping values out of the repository is what allows the brain,
the docs and the handover file to be shared at all.

## Apply when
- about to paste a credential into a file, document, or message
- writing a command that needs a token
- asked which credentials are safe to use or quote
- planning a rotation or a revocation

## Evidence
Recorded 2026-11-03 in the project handover. The Azure DevOps token for pushing lives in
`~/.env` under `ADO_PAT`; a bare copy in a home-directory text file was deleted after it was
moved there. The OpenCTI password and the Agent of Empires passphrase were not exposed.

## Anti-pattern
Rotating a token quietly and leaving the consumers to discover it.
