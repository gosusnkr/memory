---
id: aoe_attachments_do_not_reach_prime_agent
title: "File attachments in AoE never reach a prime-agent session, and can kill it"
kind: memory
tier: 2
topic: estate/aoe
status: active
measured_on: 2026-11-18
tags: [aoe, acp, prime-agent, attachments]
supersedes: []
source_ids: [aoe_file_attachments_never_reach_prime_agent_and_an_empty_message_kills_the_sess]
---

## Claim
Do not pass files to a prime-agent structured-view session with the Agent of Empires
attachment button. The agent never sees the file, and attaching one without typing any text
kills the session. Copy the file onto the host instead - for example into `~/asset-inbox/` -
and give the agent the path.

## Why
prime-agent drops an embedded resource block that carries base64 `blob` content. With text
beside it the turn runs normally and the agent simply has no file, which is the dangerous case
because nothing reports a loss. With an empty text block - the shape AoE sends when the user
attaches a file and types nothing - dropping the blob leaves an empty prompt, admission fails
with "Prompt cannot be empty", and AoE treats that error as a fatal connection failure: it
terminates the runner, shows "Structured view agent failed to start" with misleading advice to
reinstall a different agent package, and the respawned session starts with empty context
because session loading is unavailable.

## Apply when
- giving a file to an agent running in the AoE structured view
- a session dies immediately after a file is attached
- an agent denies seeing a document the user believes they sent
- advising a user how to hand over evidence or a sample

## Evidence
Measured 2026-11-18 against prime-agent 0.10.2 in ACP mode by probing prompt block shapes
directly: `blob` resources were dropped; a probe agent denied seeing an attached JSON file and
its marker string; an empty text block plus a blob produced the fatal error. `resource_link`
blocks and `resource` blocks with inline text did not trigger it. Evidence is in AoE's
`acp_events.db` and `~/.config/agent-of-empires/debug.log`.

## Anti-pattern
Assuming an upload succeeded because the interface displayed the attachment.
