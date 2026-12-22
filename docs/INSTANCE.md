# The deployed instance: this brain on this Prime Agent server

What is actually installed on `vm-cso-misp-prod-un-001`, how a claim travels from a session
that learned it to a session that uses it, and what was measured rather than assumed.
Everything here was read from the running system on 2026-11-19 with prime-agent 0.10.2.

`README.md` says what the brain is. [SCHEMA.md](SCHEMA.md) says what an entry is.
[CURATION.md](CURATION.md) says what earns one. [INSTALL.md](INSTALL.md) says how to deploy.
This document is the one instance, end to end, including the parts that are specific to this
host and would not be true elsewhere.

---

## 1. The pieces

| Piece | Where | What it is |
|---|---|---|
| The brain | `~/dante_agent_brain`, remote `Infosec.Lab/dante_agent_brain` | 135 entry files. The only source of truth. |
| `brainctl` | the repository, run from `.venv/bin/python` | validate, stats, export, import. One validator, no second schema. |
| Harness state | `~/.prime/agent/harness/harness_state.json` (0600, 320 KB) | What a Prime session loads. A **build artefact**, rewritten on every sync. |
| Standing rules | `~/.prime/agent/AGENTS.md` | Rendered from `kind: prompt` entries, between `<!-- agent-brain:start -->` markers. |
| Sync | `agent-brain-sync.timer` / `.service` (systemd user units) | `git pull` + `bin/deploy-prime 0,1,2`, hourly and 3 minutes after boot, plus backup pruning. |
| Health | `bin/brain-check` | Reads the four rungs back out of the system. |
| Session state | `~/.prime/agent/session-artifacts/<session-id>/harness/harness_state.json` | Per-session scratch memory. Not the brain. The harvest input. |

The agent-facing runtime is `rlm.harness.*` inside the Python kernel, implemented in
`prime-agent-runtime/src/rlm/harness.py`. The digest that appears at the top of a session is
built by the compiled binary (`pa-core/src/session_engine/harness_digest.rs`), not by that
module.

---

## 2. The cycle

```
   a session learns something
             |
             v
   [1] CAPTURE      rlm.harness.create_memory(...) or refine.run()
             |      -> session-local state, or global state, owner != agent-brain
             v
   [2] HARVEST      brainctl import --state <state> --out /tmp/new.json
             |      -> JSON for review. Never straight into brain/.
             v
   [3] CURATE       one claim, a mechanism, triggers, dated evidence, a tier
             |      -> brain/<kind>/tier<n>/<topic>/<id>.md
             v
   [4] ADMIT        pull request; CI runs brainctl validate
             |      -> schema, duplicate claims, credential shapes, tier 0/1 denylist
             v
   [5] PUBLISH      agent-brain-sync.timer -> git pull + deploy-prime
             |      -> harness_state.json (entries) + AGENTS.md (standing rules)
             v
   [6] RECALL       three channels: the prompt file, the digest, explicit search
             |
             v
   [7] AMEND        supersede, prune, delete -> back to [3]
```

Steps 1, 5 and 6 are automatic on this host. Steps 2, 3, 4 and 7 are deliberately manual: the
brain's value is what it refuses to admit, and an automatic admission path has no refusal in
it.

---

## 3. Storage

### What an entry is on disk
One markdown file with YAML front matter and four mandatory sections. The file is canonical.
The harness state, a `CLAUDE.md`, anything else is rendered **from** it and is never edited in
place - an edit to the state file survives until the next sync, which is at most an hour.

### Tiers decide where an entry may travel
- **tier 0** - how an agent works. 52 entries.
- **tier 1** - engineering craft. 69 entries.
- **tier 2** - this estate only. 13 active entries.

CI rejects a tier 0 or tier 1 entry containing any term from `schema/deny-terms.txt`, so the
portable tiers cannot carry the organisation's names. This host exports `--tiers 0,1,2`,
because it is the host the tier 2 entries describe. Anywhere else, export `0,1`.

### The two scopes inside Prime
| | Global | Session-local |
|---|---|---|
| File | `~/.prime/agent/harness/harness_state.json` | `<session-artifacts>/<id>/harness/harness_state.json`, and see below |
| Lives for | every session on this host | one session |
| Written by | the brain's export, and `rlm.harness.*` with `global_=True` | `rlm.harness.*` by default, and `/refine` by default |
| Holds the brain | yes | no |

`rlm.harness.search("ingress dns", limit=3)` returns `[]` in a session with an empty local
state, while the same query with `global_=True` returns the ingress entries. That is the
single most expensive mistake available here: the search defaults to the scope the brain is
not in, and an empty list looks exactly like an empty brain. It is why the standing rule
spells out `global_=True`.

**"Local" is two different files in this deployment.** The kernel's local scope is the one
named by `RLM_HARNESS_STATE_DIR`, under `session-artifacts/<session-id>/`. The host-side
refiner writes to `~/.prime/agent/sessions/harness/harness_state.json` instead. Measured
2026-11-19: a `refine.run()` that reported `create memory: prime-brain-delivery-measured-...`
landed in the second file, while `rlm.get_harness_state()` in that same session still returned
zero entries and zero refinements. Two consequences, both of which matter for the cycle:

- a memory written by refinement is **not** readable by `rlm.harness.search()` in the session
  that produced it, in either scope
- that file is shared rather than per-session, so it accumulates - it already held entries
  from 2026-11-09 when this was measured

Anything written there is a harvest candidate and nothing else. `bin/brain-check` counts it,
along with every per-session state, under `stranded in session states`.

### Ownership, and why the agent's own memories are never deleted
Every entry the export writes carries `metadata.owner = "agent-brain"`. The Prime adapter
removes **only** owned entries before writing, so anything a session wrote itself survives a
sync. On 2026-11-19 the state held 134 owned entries and 0 unowned. Unowned entries are not
noise - they are the harvest queue, and `bin/brain-check` counts them.

### Concurrency and durability
`harness.py` takes a lock directory with an owner file, considers a lock stale after 10
seconds, writes to a temporary file and does an atomic replace, and reloads whenever the file's
mtime no longer matches what it last saw. So a sync that lands mid-session is picked up by the
next harness call in that session: the four entries added at 05:40 were returned by
`rlm.harness.search` in a session that had started at 05:28. `bin/deploy-prime` copies the
state to `harness_state.json.bak-<timestamp>` before every export, and the sync unit deletes
backups older than seven days.

A global master switch exists: `harnessRefinements: false` in `~/.prime/agent/settings.json`
makes every harness read and write raise. The key is absent on this host, which means enabled.

---

## 4. Usage: the three channels, and what each one actually delivers

This is the part that decides whether the brain changes behaviour, so each channel below was
measured rather than reasoned about.

### Channel 1 - the standing rules, in the system prompt, always
`kind: prompt` entries are rendered into `~/.prime/agent/AGENTS.md`. Prime discovers
`AGENTS.md` files and concatenates them whole into the `project-context` layer of the system
prompt - 13144 chars in this repository's sessions, carrying both the brain's block and the
project's own handover file. `prime-agent prompt | grep -c 'Search the brain before acting'`
returns 1, which reads the assembled prompt rather than the file.

This channel is unconditional and has no ranking, so it is the only place a rule that must
apply to **every** session can live. It is also the expensive one: every rule costs tokens in
every session. There is exactly one entry in it.

### Channel 2 - the digest, at the top of the session
A user message tagged `[harness-digest]` carrying `# Continual Harness State`: the counts per
kind, then a few entries per kind as one-line summaries, then `+N more`.

Measured with two subagents spawned at the same moment, one with a neutral prompt and one
whose task named postgres, containment, docker networks, ingress TLS and split-horizon DNS:

- both received **exactly 3 memory entries** and `+127 more`, and the counts
  `prompt: 1, memory: 130, skill: 3, subagent: 0, factory: 0`
- both received the **same three entries**, in `path` then `title` order - the api-design
  topic, which sorts first - despite completely different task wording
- each summary is truncated to ~120 characters, and ids carry a display-only `global:` prefix
- all 3 skills appeared, because there are only 3

The brain's own entry `a_digest_is_a_sample_not_the_memory` warns about exactly this reading:
the implementation scores entries by term overlap against the goal and the newest messages,
and path-then-title is the **tie-break when nothing scores**. A session-start digest is built
before any conversation exists, so it has nothing to score and shows the tie-break. Both
measurements above are session-start digests and confirm the cap and the fallback, not the
ranking.

What follows from that is the practical point: **the digest is a routing hint, not the
memory.** With 130 entries installed, 3 are visible. An entry that is never searched for is,
for most sessions, not read.

### Channel 3 - explicit search, on demand
```python
rlm.harness.search("<topic terms>", limit=10, global_=True)
rlm.get_harness_state(global_=True).entries["memory"]["<id>"].content
```
Ranking is weighted term overlap over an entry's title, content, path and id, discounted by
document frequency - rare terms decide. Common words ("report", "done", "load") are worthless
as queries because they appear in most entries.

This is the channel the standing rule in channel 1 exists to trigger. That is the whole
delivery design in one sentence: **an always-present rule tells the agent to use a channel
that is ranked and unlimited, because the always-present channel cannot hold the content and
the ranked channel cannot guarantee arrival.**

Measured recall on natural phrasing: 13 of 16 queries put the right entry in the top 3; see
[recall-benchmark.md](recall-benchmark.md). The three misses are queries made only of common
words, which is a property of the ranker.

---

## 5. Amendment, forgetting, cleaning

### Amend by superseding, never by appending
A corrected claim is a new file with a new id listing the old id in `supersedes`, and the old
entry becomes `status: superseded`. CI fails if the superseded entry is still active. Only
active entries export, so the old claim leaves every harness on the next sync while its
history stays in the repository.

Done once here: `threat_machina_host_port_map` claimed only sshd listens on this host and that
ports 8000 and 8080 belong to the Cortex TIP containers. A `ss -tlnp` on 2026-11-19 showed the
ingress holding 80 and 443 and those ports free. It is superseded by
`threat_machina_host_services_2026_11`.

### Forgetting is a delete, and it is the main activity
Deleting the file removes the entry from the brain, and the next sync removes it from the
harness - `deploy-prime` drops every owned entry before writing the current set, so removal
propagates without anyone touching the state file. Pruning is quarterly: read the largest
topic with `brainctl stats`, and for each entry ask whether it changed a decision in the last
three months.

Three kinds of thing are refused at curation rather than deleted later: session status and
in-flight work, one-off numbers with no rule attached, and restatements of general knowledge.
Of 29 entries harvested from this host's session states on 2026-11-19, 20 were written and 9
were dropped as status.

### Cleaning the other stores
- Session-local states are per-session and expire with their session artefacts.
- Unowned entries in the global state are the harvest queue; after curation, delete the
  original with `rlm.harness.delete_memory(id, global_=True)` so the brain's copy is the only
  one. Done once, for the AoE attachment entry, which was otherwise outranking its curated
  replacement in search.
- State backups older than seven days are deleted by the sync unit.

---

## 6. Capture: how a session writes anything down at all

Two paths, and they differ in who decides:

**The agent writes directly.** `rlm.harness.create_memory`, `create_skill`,
`create_prompt_note`, `create_subagent`, with `global_=True` to reach the global store. Takes
effect immediately, no review.

**Refinement.** `await refine.run()` from the kernel, or `/refine` from the user. The call
returns at once and runs at the end of the turn: a second model reads the trajectory and the
current state and proposes a JSON edit list, the edits are applied, faulty edits are reverted,
and the agent is told what changed in a harness message. The event is appended to the state's
`refinements` list. Its own instructions prefer local scope and tell it to prefer an empty
edit list over a speculative memory.

Neither path puts anything in the brain. Both produce candidates in a harness state, which is
where step 2 of the cycle starts. The deliberate consequence is that **nothing enters the
brain without a human-readable diff** - the admission control is the pull request, not the
agent's judgement in the moment.

---

## 7. Checking it: `bin/brain-check`

```
$ ~/dante_agent_brain/.venv/bin/python ~/dante_agent_brain/bin/brain-check
```

It reports four rungs, each read from the thing it names rather than from configuration:

| Rung | What it reads | What a failure means |
|---|---|---|
| present | `brainctl validate`, `git status` | the brain is not publishable, or the repository is behind |
| imported | the state file | the export went somewhere else, or the state has drifted from the repository |
| executed | `systemctl --user` | the sync has not run, so the state is a snapshot of whenever someone last remembered |
| published | `AGENTS.md`, `prime-agent prompt` | the standing rules exist on disk but do not reach the model |

It also prints the number of unowned entries - the harvest backlog - and the age of the state
file. Exit code is the number of failed checks.

Result on 2026-11-19: all checks passed. 134 active entries installed across tiers 0, 1 and 2;
0 uncurated; last sync successful; 1 of 1 standing rules found in the assembled prompt.

---

## 8. Failure modes this instance has actually hit

| Symptom | Cause | What it looked like |
|---|---|---|
| "The brain is empty" | `search` without `global_=True` reads the session-local store | an empty list, indistinguishable from no entries |
| The brain stops growing | the harvest step has no owner and no schedule | 29 entries stranded in session states for two and a half weeks |
| The harness drifts from the repository | the re-export was a thing someone remembered | fixed by making it a timer |
| A curated entry is outranked by its own source | the original was left in the global state | the uncurated AoE entry ranked above its replacement |
| A dated claim quietly rots | nothing re-measures a snapshot | the port map, correct in October, wrong in November |
| A query returns nothing useful | every term in it is common across the corpus | "should I report this as done" |

---

## 9. What this instance deliberately does not do

- **No embeddings or vector index.** The measured failure was synonym mismatch in trigger
  wording, which is a text edit in a handful of entries. A new retrieval system would not have
  been measured against anything.
- **No automatic admission.** See section 6.
- **No writes from the harness back into `brain/`.** One direction only: repository -> harness.
- **No secrets, at any tier.** `brainctl validate` fails on credential-shaped strings, and
  tier 2 entries name where a credential lives, never its value.
- **No second schema.** `brainctl/validate.py` is the whole contract.

---

## 10. Reproducing this instance on another host

```bash
git clone <remote> ~/dante_agent_brain && cd ~/dante_agent_brain
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -m brainctl validate
bin/deploy-prime 0,1              # 0,1,2 only on the host the tier 2 entries describe
cp deploy/systemd/agent-brain-sync.* ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now agent-brain-sync.timer
.venv/bin/python bin/brain-check
```

The timer needs `git pull` to work unattended (a credential helper for the user it runs as)
and `loginctl enable-linger <user>` to run while nobody is logged in.
