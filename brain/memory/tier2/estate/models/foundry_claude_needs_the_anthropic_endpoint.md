---
id: foundry_claude_needs_the_anthropic_endpoint
title: "Claude on Azure Foundry needs the native Anthropic endpoint, not Responses"
kind: memory
tier: 2
topic: estate/models
status: active
measured_on: 2026-11-02
tags: [foundry, azure, claude, reasoning, prime-agent]
supersedes: []
source_ids: []
---

## Claim
Route Claude deployments on Azure AI Foundry through
`https://<resource>.services.ai.azure.com/anthropic/v1/messages` with
`anthropic-version: 2023-06-01` and the resource key in `x-api-key`. In Prime Agent that
means `"api": "anthropic-messages"` and a base URL ending in `/anthropic`, because the
client appends `/v1/messages` itself.

## Why
The same Foundry resource also exposes an OpenAI-shaped Responses route. That route accepts
a Claude model id and returns HTTP 200, so it looks correct, but it carries
`reasoning.effort`, which is not a Claude control. The request succeeds, the effort is
discarded, and the reply comes back with `reasoning_tokens: 0` and no thinking block. The
native route carries Claude's own controls instead: `thinking: {"type": "adaptive"}` with
`output_config: {"effort": ...}` on adaptive models, and
`thinking: {"type": "enabled", "budget_tokens": N}` on older ones. Nothing errors in the
broken configuration, so the only way to see it is to read the response for a thinking
block rather than to check the status code.

## Apply when
- adding a Claude deployment to a client that also speaks OpenAI protocols
- a reasoning model returns answers but never a thinking block
- an effort or reasoning-level setting appears to have no effect
- choosing a base URL for a vendor-specific model on a multi-vendor gateway

## Evidence
Measured 2026-11-02 on prime-agent 0.10.2 against a Foundry resource. Through
`/openai/v1/responses`, seven Claude deployments returned 200 with `reasoning_tokens: 0` at
every effort; GPT deployments on the same key and endpoint returned real reasoning blocks,
which ruled out the key, the resource and any global switch. Through
`/anthropic/v1/messages`, all seven returned a `thinking` block. A loopback capture of the
client's outgoing request confirmed it sends the selected effort rather than a fixed value.

## Anti-pattern
Reading HTTP 200 as proof that a parameter was honoured.
