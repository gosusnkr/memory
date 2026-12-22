"""Prime Agent adapter - the reference implementation.

Prime keeps its continual harness in a single JSON file: entries live under
state["entries"][kind][id] with a fixed set of fields. This adapter renders brain entries
into that shape and reads them back out.

The repository is the source of truth. `render` REPLACES every entry that this repository
owns (they are tagged in metadata) and leaves anything Prime created itself alone, so a
sync never silently deletes a memory the agent wrote during a session.
"""
from __future__ import annotations

import datetime
import json
import pathlib

from .. import model

OWNER = "agent-brain"
NAME = "prime"


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _content(entry: model.Entry) -> str:
    """Prime stores one text blob per entry, so the sections are flattened in order."""
    sections = entry.sections
    parts = [sections.get("Claim", "")]
    for name in ("Why", "Apply when", "Evidence", "Anti-pattern"):
        if sections.get(name):
            parts.append(f"{name}: {sections[name]}")
    if entry.measured_on:
        parts.append(f"Measured: {entry.measured_on}")
    return "\n\n".join(p.strip() for p in parts if p.strip())


def render(entries: list[model.Entry], state_path: pathlib.Path, tiers=(0, 1)) -> dict:
    """Write the selected tiers into a Prime harness_state.json. Returns a summary."""
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    state.setdefault("entries", {})
    for kind in model.KINDS:
        state["entries"].setdefault(kind, {})

    owned = {kind: [eid for eid, e in state["entries"][kind].items()
                    if (e.get("metadata") or {}).get("owner") == OWNER]
             for kind in state["entries"]}
    removed = 0
    for kind, ids in owned.items():
        for eid in ids:
            del state["entries"][kind][eid]
            removed += 1

    written = 0
    for entry in entries:
        if entry.tier not in tiers or entry.status != "active":
            continue
        state["entries"].setdefault(entry.kind, {})[entry.id] = {
            "id": entry.id,
            "kind": entry.kind,
            "title": entry.title,
            "content": _content(entry),
            "path": entry.topic,
            "scope": "global",
            "reference": {},
            "arguments": {},
            "metadata": {"owner": OWNER, "tier": entry.tier, "source_ids": list(entry.source_ids)},
            "source": "agent",
            "created_at": _now(),
            "updated_at": _now(),
            "version": 1,
        }
        written += 1

    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state, indent=1))
    return {"adapter": NAME, "written": written, "replaced": removed, "target": str(state_path)}


MARKER_START = "<!-- agent-brain:start -->"
MARKER_END = "<!-- agent-brain:end -->"


def render_agents_md(entries: list[model.Entry], path: pathlib.Path, tiers=(0, 1)) -> dict:
    """Write the prompt-kind entries into an AGENTS.md context file.

    The harness digest ranks memories by term overlap and shows a few per kind, so a rule
    that must apply to every session cannot live there. A context file is read whole, every
    session, so the standing rules go here and the memories stay in the digest. Rendered
    from the same entries, because a rule maintained in two places is a rule that will
    disagree with itself.
    """
    selected = [entry for entry in entries
                if entry.kind == "prompt" and entry.tier in tiers and entry.status == "active"]
    body = [MARKER_START, "# Standing rules", ""]
    for entry in selected:
        body.append(f"## {entry.title}")
        body.append("")
        body.append(entry.claim())
        body.append("")
    body.append(MARKER_END)
    block = "\n".join(body)

    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    if MARKER_START in existing and MARKER_END in existing:
        head = existing[: existing.index(MARKER_START)]
        tail = existing[existing.index(MARKER_END) + len(MARKER_END) :]
        output = f"{head}{block}{tail}"
    else:
        output = f"{existing}\n{block}\n" if existing.strip() else f"{block}\n"

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(output, encoding="utf-8")
    return {"adapter": NAME, "rules": len(selected), "target": str(path)}


def ingest(state_path: pathlib.Path, tier: int = 2) -> list[dict]:
    """Read a Prime harness state back into entry-shaped dicts, for curation.

    Output is deliberately NOT written straight into brain/: every imported entry has to be
    curated by a human or an agent against docs/CURATION.md before it earns a file.
    """
    state = json.loads(state_path.read_text())
    out = []
    for kind, items in (state.get("entries") or {}).items():
        for eid, item in items.items():
            if (item.get("metadata") or {}).get("owner") == OWNER:
                continue
            out.append({
                "id": eid,
                "kind": kind if kind in model.KINDS else "memory",
                "tier": tier,
                "title": item.get("title", eid),
                "topic": item.get("path", "general"),
                "content": item.get("content", ""),
            })
    return out
