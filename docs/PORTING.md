# Porting the brain to another harness

An adapter renders entries into one harness's native format. It is small on purpose: about
sixty lines, no shared base class, no plugin registry. Two adapters ship here - `prime`
(a JSON state file) and `claude-code` (a markdown file plus skill directories) - and they
share nothing except the `Entry` model. That is the point: if a third format needs something
neither of them has, it does not have to fight an abstraction built for the first two.

## The contract

A module in `brainctl/adapters/` exporting:

```python
NAME = "my-harness"

def render(entries: list[model.Entry], target: pathlib.Path, tiers=(0, 1)) -> dict:
    """Write the selected tiers into the harness's format. Return a summary dict."""
```

Register it in `brainctl/adapters/__init__.py`:

```python
from . import claude_code, my_harness, prime

ADAPTERS = {prime.NAME: prime, claude_code.NAME: claude_code, my_harness.NAME: my_harness}
```

That is the whole integration. `brainctl export --adapter my-harness --out ...` now works.

## What an adapter reads

```python
entry.id            # stable identifier, equals the filename stem
entry.title         # one line
entry.kind          # memory | prompt | skill
entry.tier          # 0 | 1 | 2
entry.topic         # slash path, useful for grouping
entry.status        # active | superseded - render only active
entry.measured_on   # ISO date or ""
entry.tags          # tuple
entry.source_ids    # provenance, usually not rendered
entry.sections      # {"Claim": ..., "Why": ..., "Apply when": ..., "Evidence": ...}
entry.claim()       # the Claim section
```

Use `entry.sections` rather than parsing `entry.body`. The section names are stable and
validated in CI.

## Four rules an adapter must follow

**1. Never destroy what the harness wrote itself.**
A harness accumulates its own memories during use. An export that wipes them will be run once
and then never again. Mark what you own and remove only that:

```python
owned = [k for k, v in existing.items() if v.get("metadata", {}).get("owner") == "agent-brain"]
```

The Claude Code adapter does the same thing with comment markers in `CLAUDE.md`.

**2. A second export must be a no-op.**
Running the export twice must leave the target byte-identical. Appending adapters produce files
that double in size every sync and are then deleted by an annoyed human. Both shipped adapters
have a test for this; write one for yours.

**3. Answer the delivery-channel question explicitly.**
Decide which route each kind takes into the model, and say so in the adapter's docstring.
`kind: prompt` entries are standing rules and need a channel that is always present; `kind:
memory` entries are recall and may go to a ranked or searched store. If the harness has only a
ranked store, render the rules there too and say in the docstring that the guarantee is weaker,
rather than letting a reader assume a rule always arrives.

Verify it from the model's side, not the file's. Write a unique token into the channel, start a
session, and ask the model to repeat the token. If a documented channel returns nothing, prove
your test can detect a working one before concluding the channel is broken - that positive
control is what separates "the feature does not work" from "my test does not work".

**4. Render one way: out.**
The repository is the source of truth. If you also need to pull entries back from a harness for
curation, write a separate `ingest()` that outputs JSON for review - never one that writes
`brain/` files directly. Two writers of one fact is the failure mode this repository exists to
avoid.

## Tiers

Default to `tiers=(0, 1)`. Tier 2 is estate-specific and should only be exported on the machine
it describes, by explicit request.

## Testing an adapter

Add to `tests/test_brainctl.py`:

- an export into an empty target produces the expected entry count
- an export over an existing target preserves foreign content
- a second export changes nothing

Then run `python -m pytest tests -q`.

## Formats that need more than text

For a harness with a database or an API rather than files, `--out` can be a connection string or
a config path - it is just a `pathlib.Path` the adapter interprets. Keep the three rules; the
shape of the target does not change them.
