"""The entry model: one file, one durable claim.

An Entry is the only unit this repository stores. Everything else - the Prime harness
state, a CLAUDE.md, whatever harness comes next - is rendered FROM entries and is never
a second source of truth.
"""
from __future__ import annotations

import dataclasses
import pathlib
import re

import yaml

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.DOTALL)

KINDS = ("memory", "prompt", "skill")
TIERS = (0, 1, 2)
STATUSES = ("active", "superseded")
SECTIONS = ("Claim", "Why", "Apply when", "Evidence")
REQUIRED = ("id", "title", "kind", "tier", "topic")
# Every key an entry may carry. Anything else is a typo, and a typo is silent: `tag:` for
# `tags:` parses fine, drops the value, and nothing downstream can tell it was ever written.
FIELDS = REQUIRED + ("status", "measured_on", "tags", "supersedes", "source_ids")


@dataclasses.dataclass(frozen=True)
class Entry:
    id: str
    title: str
    kind: str
    tier: int
    topic: str
    status: str
    body: str
    path: pathlib.Path
    measured_on: str = ""
    tags: tuple[str, ...] = ()
    supersedes: tuple[str, ...] = ()
    source_ids: tuple[str, ...] = ()

    @property
    def sections(self) -> dict[str, str]:
        """The body split on its level-2 headings, in document order."""
        out: dict[str, str] = {}
        current = None
        for line in self.body.splitlines():
            if line.startswith("## "):
                current = line[3:].strip()
                out[current] = ""
            elif current is not None:
                out[current] += line + "\n"
        return {k: v.strip() for k, v in out.items()}

    def claim(self) -> str:
        return self.sections.get("Claim", "").strip()


def parse(path: pathlib.Path) -> Entry:
    """Read one entry file. Raises ValueError with the path on any malformed input."""
    text = path.read_text(encoding="utf-8")
    match = FRONT_MATTER.match(text)
    if not match:
        raise ValueError(f"{path}: no YAML front matter")
    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:
        # The usual cause is an unquoted title containing a colon, which YAML reads as a
        # second key. Report it as a problem with this file rather than a traceback.
        raise ValueError(f"{path}: front matter is not valid YAML ({exc.args[0]})") from None
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: front matter is not a mapping")
    missing = [k for k in REQUIRED if k not in meta]
    if missing:
        raise ValueError(f"{path}: front matter missing {', '.join(missing)}")
    unknown = sorted(k for k in meta if k not in FIELDS)
    if unknown:
        raise ValueError(f"{path}: front matter has unknown key(s) {', '.join(unknown)}")
    return Entry(
        id=str(meta["id"]),
        title=str(meta["title"]),
        kind=str(meta["kind"]),
        tier=int(meta["tier"]),
        topic=str(meta["topic"]),
        status=str(meta.get("status", "active")),
        body=match.group(2),
        path=path,
        measured_on=str(meta.get("measured_on", "") or ""),
        tags=tuple(meta.get("tags") or ()),
        supersedes=tuple(meta.get("supersedes") or ()),
        source_ids=tuple(str(s) for s in (meta.get("source_ids") or ())),
    )


def load(root: pathlib.Path) -> list[Entry]:
    """Every entry under brain/, sorted by id so output is reproducible."""
    entries = [parse(p) for p in sorted((root / "brain").rglob("*.md"))]
    return sorted(entries, key=lambda e: e.id)


def render(entry: Entry) -> str:
    """The inverse of parse(): the canonical on-disk text for an entry."""
    meta = {
        "id": entry.id,
        "title": entry.title,
        "kind": entry.kind,
        "tier": entry.tier,
        "topic": entry.topic,
        "status": entry.status,
    }
    if entry.measured_on:
        meta["measured_on"] = entry.measured_on
    if entry.tags:
        meta["tags"] = list(entry.tags)
    if entry.supersedes:
        meta["supersedes"] = list(entry.supersedes)
    if entry.source_ids:
        meta["source_ids"] = list(entry.source_ids)
    front = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True).strip()
    return f"---\n{front}\n---\n{entry.body.rstrip()}\n"
