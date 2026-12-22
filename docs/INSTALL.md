# Install, deploy, verify

Three sections: get `brainctl` running, push the brain into a harness, and prove it arrived.
Everything here is copy-pasteable and every step has a check you can read with your own eyes.

---

## 1. Install

Requirements: Python 3.10 or newer, and `git`. One dependency, PyYAML.

```bash
git clone https://dev.azure.com/Aldar-Atlas/Infosec.Lab/_git/dante_agent_brain
cd dante_agent_brain

python3 -m venv .venv
. .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

If `python3 -m venv` fails with a message about `ensurepip`, the distribution ships
`venv` separately (Debian and Ubuntu put it in `python3-venv`). Either install that
package, or use `uv`, which needs no system package:

```bash
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
```

Check it:

```bash
python -m brainctl validate
```

Expected:

```
OK <n> entries, no problems
```

`<n>` is however many entries the repository holds today; `brainctl stats` prints the same
number and the split by tier. The count is not the check - the absence of `FAIL ...` lines is.
A non-zero exit and a list of `FAIL ...` lines means the brain is not publishable; fix those
before exporting anything. Run the test suite too:

```bash
pip install pytest
python -m pytest tests -q
```

Expected: no failures.

### Optional: put brainctl on your PATH

```bash
alias brainctl="PYTHONPATH=$(pwd) $(pwd)/.venv/bin/python -m brainctl"
```

`PYTHONPATH` is required: the repository is not installed into the virtualenv, so without
it the alias only works while you are standing in the repository.

The rest of this document writes `python -m brainctl`; `brainctl` works identically.

---

## 2. Deploy into a harness

Each harness gets its own subsection below. They differ in file format and in which delivery
channels exist, not in content: the same entries feed all of them.

### 2.1 Prime Agent (reference implementation, and the first deployment)

Prime Agent is where the brain was built and proven first, so this section is the most
detailed and the only one with end-to-end deployment evidence behind it. Nothing here is
required by the format - see [PORTING.md](PORTING.md) for the neutral contract.

Prime keeps its continual harness in one JSON file. Global entries, which is what you want
for a brain, live in:

```
~/.prime/agent/harness/harness_state.json
```

Back it up first, then export:

```bash
cp ~/.prime/agent/harness/harness_state.json ~/harness_state.backup.json

python -m brainctl export --adapter prime \
  --out ~/.prime/agent/harness/harness_state.json \
  --tiers 0,1
```

Expected output:

```json
{
 "adapter": "prime",
 "written": <active entries in the selected tiers>,
 "replaced": 0,
 "target": "/root/.prime/agent/harness/harness_state.json"
}
```

`written` is how many entries this repository put in. With the default `--tiers 0,1` that is
the tier 0 and tier 1 lines of `brainctl stats`, which is lower than the total because tier 2
is excluded. `replaced` is how many entries from a PREVIOUS export were removed first - zero on
the first run, non-zero afterwards. Entries that Prime wrote itself are never touched, because
the adapter only removes entries tagged `metadata.owner == "agent-brain"`.

Start a new Prime session; the entries appear in the harness digest at the top of the session.

**Standing rules go in a context file, not in the digest.** The digest shows only three
entries per kind, ranked by term overlap against the goal and the newest messages - and a
session-start digest has nothing to score yet, so it falls back to path-then-title order. A
rule that must apply to every session cannot live there; see
[INSTANCE.md](INSTANCE.md#4-usage-the-three-channels-and-what-each-one-actually-delivers)
for the measurement. `--agents-md` renders the `kind: prompt` entries into an
`AGENTS.md`, which Prime reads whole into the system prompt of every session:

```bash
python -m brainctl export --adapter prime \
  --out ~/.prime/agent/harness/harness_state.json \
  --agents-md ~/.prime/agent/AGENTS.md \
  --tiers 0,1
```

`bin/deploy-prime` does this for you. The block is written between
`<!-- agent-brain:start -->` and `<!-- agent-brain:end -->`, so anything you wrote outside the
markers survives and re-running is idempotent. Verify it landed:

```bash
prime-agent prompt | grep -c 'Search the brain before acting'   # must be 1
```

That reads the assembled prompt rather than the file, which is the only check that proves the
rule reaches the model.

**Add tier 2 only on the machine it describes:**

```bash
python -m brainctl export --adapter prime --out ~/.prime/agent/harness/harness_state.json --tiers 0,1,2
```

### 2.2 Claude Code (portability proof)

Claude Code reads `CLAUDE.md` from the project root and skills from `.claude/skills/`.

`brainctl` is not installed as a package, so `python -m brainctl` only resolves when the
repository is the working directory. Run it from the repository and give absolute paths
for the target project:

```bash
cd /path/to/dante_agent_brain

.venv/bin/python -m brainctl export \
  --adapter claude-code \
  --out /path/to/your/project/CLAUDE.md \
  --skills /path/to/your/project/.claude/skills
```

Expected:

```json
{"adapter": "claude-code", "written": <entries>, "topics": <topics>, "target": "/path/to/your/project/CLAUDE.md"}
```

The brain is written between two markers:

```
<!-- agent-brain:start -->
...generated...
<!-- agent-brain:end -->
```

Anything you wrote outside those markers survives. Re-running is idempotent: the block is
replaced, not appended. This is tested (`test_claude_code_export_preserves_text_outside_the_markers`).

### 2.3 Any other harness

Write an adapter - about 60 lines. See [PORTING.md](PORTING.md).

---

## 3. Verify

Do not assume the export worked because the command exited 0. Each check below reads the
thing the agent will actually read.

### 3.1 The brain itself

```bash
python -m brainctl validate && python -m brainctl stats
```

`stats` prints the entry count, the split by tier, and the topics. If a tier is empty that you
expected to be full, the export filter will silently produce nothing - catch it here.

### 3.2 Prime: the entries are in the state file

```bash
python - <<"EOF"
import json, pathlib
state = json.loads(pathlib.Path.home().joinpath(".prime/agent/harness/harness_state.json").read_text())
mine = [e for k in state["entries"] for e in state["entries"][k].values()
        if (e.get("metadata") or {}).get("owner") == "agent-brain"]
print(len(mine), "entries owned by agent-brain")
print("tiers:", sorted({e["metadata"]["tier"] for e in mine}))
print("sample:", mine[0]["title"] if mine else "NONE")
EOF
```

The count must match `written` from the export. If it is zero, you exported to the wrong path -
Prime also keeps per-session state under `~/.prime/agent/session-artifacts/<id>/harness/`, which
is NOT the global brain.

### 3.3 Prime: the agent can actually see them

Start a session and ask it, in the Python REPL:

```python
rlm.get_harness_state(global_=True).entries["memory"]["<some_entry_id>"].title
```

If that returns the title, the brain is live in the session, not just on disk.

### 3.4 Claude Code: the block is present and bounded

```bash
grep -c "agent-brain:start" CLAUDE.md     # must be 1
grep -c "agent-brain:end" CLAUDE.md       # must be 1
wc -c CLAUDE.md
```

Export a second time and compare: the file must be byte-identical. A growing `CLAUDE.md` means
the markers were damaged by hand.

### 3.5 No secrets left the building

The check that matters most, because this content gets copied everywhere:

```bash
python -m brainctl validate            # credential-shaped strings fail the run
```

If you have a scanner available, scan the repository itself on every push. The CI definition in
`azure-pipelines.yml` runs validation; add your own secret scan step alongside it.

---

## 4. Keeping it current

A brain is only useful if it is pruned. The loop:

1. The agent learns something during a session and writes it into its own harness state.
2. Extract those entries for review:
   ```bash
   python -m brainctl import \
     --state ~/.prime/agent/harness/harness_state.json \
     --out /tmp/new-entries.json
   ```
   This deliberately writes JSON, not `brain/` files. Nothing enters the brain unreviewed.
3. Curate per [CURATION.md](CURATION.md): merge duplicates, de-identify, drop what expires.
4. Open a pull request. CI runs `brainctl validate`.
5. Re-export to every harness that consumes the brain.

### Do not leave step 5 to memory

The brain and the harness drift apart the moment the re-export is a thing someone remembers
to do. `deploy/systemd/` holds a user service and timer that pull the repository and run
`bin/deploy-prime` every hour and three minutes after boot:

```bash
cp deploy/systemd/agent-brain-sync.* ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now agent-brain-sync.timer
systemctl --user start agent-brain-sync.service    # run it once now
```

The service needs `git pull` to work without a prompt, so configure a credential helper for
the user it runs as. It requires lingering (`loginctl enable-linger <user>`) to run while
nobody is logged in. Check it with:

```bash
systemctl --user list-timers agent-brain-sync.timer
journalctl --user -u agent-brain-sync.service -n 20
```

The last lines of a healthy run are the `in state:` and `by tier:` counts, which are read
back out of the state file rather than reported by the exporter.

---

## 5. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `no YAML front matter` | File does not start with `---` on line 1 | Add the front matter block |
| `filename does not match id` | Renamed one without the other | Keep `<id>.md` equal to the `id` field |
| `missing or empty section '## Why'` | Claim with no mechanism | Write why it is true, or delete the entry |
| `identical claim to ...` | Two entries saying the same thing | Merge, list both in `source_ids` |
| `found estate term(s)` | A tier 0/1 entry names your organisation | Rewrite generically, or mark it tier 2 |
| `looks like a ... credential` | A token-shaped string in an entry | Remove it, and rotate the credential |
| Export says `written: 0` | Tier filter excluded everything | Check `--tiers` and entry `status` |
| Entries missing in Prime | Wrote to session state, not global | Export to `~/.prime/agent/harness/harness_state.json` |
