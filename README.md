# dante_agent_brain

A portable, evidence-backed memory for AI coding agents.

An agent that works on a codebase for weeks learns things: which checks lie, which failure
modes repeat, which shortcuts cost a day. Most harnesses keep that in a private store, in
their own format, and it dies with the harness. This repository is that memory written down
in one neutral format, reviewed like code, and rendered into whatever harness is in use.

**The repository is the source of truth. Harness state is a build artifact.** Entries are
edited here and exported outward. Nothing is ever edited in a harness and hoped back.

**The brain is harness-neutral. Prime Agent is the first use case, not the definition.**
Entries, tiers, sections and the validation rules are deliberately free of any harness's
vocabulary, and nothing in `brain/` names a product. Prime Agent is simply where this was
built and proven first, so it has the most complete adapter and the only end-to-end
deployment evidence. Claude Code ships alongside it to keep the neutrality honest: a format
the first adapter cannot describe is a format the model was overfitted to. When a harness
detail genuinely matters, it belongs in an adapter, in `docs/INSTALL.md`, or in a tier 2
entry - never in a tier 0 or tier 1 claim.

## What an entry is

One file, one durable claim, with its evidence attached:

```
brain/memory/tier0/evidence/a_check_that_cannot_fail_proves_nothing.md
```

```markdown
---
id: a_check_that_cannot_fail_proves_nothing
title: A check that cannot fail proves nothing
kind: memory
tier: 0
topic: evidence
status: active
measured_on: 2026-10-27
tags: [verification, testing]
source_ids: [orig_entry_1, orig_entry_2]
---

## Claim
Before trusting a passing check, make it fail on purpose. ...

## Why
...

## Apply when
- ...

## Evidence
...
```

## Tiers

| Tier | Contains | Travels |
|------|----------|---------|
| 0 | How an agent should work: evidence, diagnosis, verification, delegation, reporting | Anywhere |
| 1 | Engineering practice: testing, debugging, reliability, contracts, deployment safety | Any team |
| 2 | Facts about one estate: endpoints, pipeline quirks, local conventions | Stays home |

Tier 0 and 1 must be readable by someone who has never heard of the organisation they came
from; CI enforces this with a term denylist. Tier 2 may name things, and is not exported by
default.

## Quick start

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

python -m brainctl validate                 # every CI check, on every entry
python -m brainctl stats                    # how many entries, and in which tiers

# render into Prime Agent
python -m brainctl export --adapter prime \
  --out ~/.prime/agent/harness/harness_state.json

# render into Claude Code
python -m brainctl export --adapter claude-code \
  --out ./CLAUDE.md --skills ./.claude/skills
```

Full instructions, including deployment and verification: [docs/INSTALL.md](docs/INSTALL.md).

## Documentation

| Document | Answers |
|----------|---------|
| [docs/INSTALL.md](docs/INSTALL.md) | How do I install, export into a harness, and verify it worked? |
| [docs/CURATION.md](docs/CURATION.md) | What earns an entry, what retires one, how do I write one well? |
| [docs/PORTING.md](docs/PORTING.md) | How do I support a harness that is not Prime or Claude Code? |
| [docs/SCHEMA.md](docs/SCHEMA.md) | Exactly which fields exist and what they mean. |
| [docs/INSTANCE.md](docs/INSTANCE.md) | The deployed instance: architecture, the full lifecycle, and what was measured. |
| [docs/recall-benchmark.md](docs/recall-benchmark.md) | Does the right entry come back when an agent uses its own words? |

## Two delivery channels

Any harness that consumes the brain has to answer one question: **by what route does an entry
reach the model?** In practice there are two, and they are not interchangeable.

| Channel | Carries | Reaches the model | Use for |
|---|---|---|---|
| **Standing rules** | `kind: prompt` entries | always, whole, every session | rules that must hold regardless of topic |
| **Recall** | `kind: memory` entries | when retrieved or matched | knowledge that applies to some tasks |

The failure this prevents is putting a rule in the recall channel. Recall is usually ranked,
truncated or capped, so a rule delivered that way arrives only when the task's wording happens
to match it - which is exactly when the agent least needs reminding. A rule has to be in the
channel that is always present.

Which concrete mechanism provides each channel is a harness detail. In Prime Agent the
standing-rule channel is a context file read into the system prompt, and recall is a
relevance-ranked digest plus an explicit search call. Another harness will name these
differently or expose only one of them; see [docs/PORTING.md](docs/PORTING.md).

## Why it is built this way

- **Evidence or it does not go in.** Every entry carries what was observed and when. An
  unsourced claim is folklore, and folklore compounds into confident nonsense.
- **One fact, one entry.** Entries supersede each other; they never accumulate corrections at
  the bottom. A memory with three contradictory paragraphs is worse than no memory.
- **One source of truth.** The pattern that bites hardest in practice is two producers of one
  fact plus machinery to keep them in sync. Adapters render one way: out.
- **No secrets, proven in CI.** This file set gets copied into every harness that consumes it,
  so a pasted token would spread quietly. `brainctl validate` fails the build on
  credential-shaped strings.
