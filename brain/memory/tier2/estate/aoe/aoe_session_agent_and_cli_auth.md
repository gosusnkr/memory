---
id: aoe_session_agent_and_cli_auth
title: "Which agent an AoE session runs, and why its CLI returns 401"
kind: memory
tier: 2
topic: estate/aoe
status: active
measured_on: 2026-11-09
tags: [aoe, acp, sessions, prime-agent]
supersedes: []
source_ids: [tm-aoe-acp-operational-facts]
---

## Claim
A session's structured-view agent is the `agent_name` field in
`~/.config/agent-of-empires/profiles/main/sessions.json`; `agent_name: null` means "resolve
from `[acp] default_agent` in `~/.config/agent-of-empires/config.toml` at launch". The `tool`
field is the legacy terminal command and still says `claude`; it does not govern the
structured view. Manage sessions in the web interface: `aoe acp <verb>` returns 401 against
its own daemon, and `AOE_DAEMON_URL` with `AOE_DAEMON_PASSPHRASE` is rejected as a bad bearer
token.

## Why
Two fields name an agent and only one is read by the structured view, so editing the visible
one changes nothing and looks like the setting was ignored. `default_agent` was once set to an
agent that is not installed, and every structured-view session failed to spawn with no obvious
cause; `aoe acp doctor` reports which agents are actually `[OK]`. The CLI's authentication
path to the daemon is separately broken, so the command line is not a fallback for the
interface right now.

## Apply when
- a structured-view session fails to start or starts the wrong agent
- changing which agent a session uses
- about to script session management through `aoe acp`
- the CLI returns 401 against a daemon that the browser can reach

## Evidence
Measured 2026-11-09: `default_agent` was `claude-code`, which is not installed on this host,
and sessions failed to spawn; setting it to `prime-agent`, the only agent `aoe acp doctor`
reports as `[OK]`, fixed it. `aoe acp` verbs returned 401 with and without the daemon
environment variables.

## Anti-pattern
Editing the `tool` field and expecting the structured view to change.
