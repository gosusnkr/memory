"""Checks that run in CI. A brain that cannot be trusted is worse than no brain.

Every check here exists because its absence caused a real problem: entries that restated
each other, entries that expired the week they were written, and - the one that matters -
the risk of a credential being pasted into a memory and then rendered into every harness
that consumes this repository.
"""
from __future__ import annotations

import pathlib
import re

from . import model

# The shape of a front-matter value, not its meaning. Each one is here because the mistake it
# catches is silent: a mistyped topic makes a new group of one, a free-text date defeats every
# "what is stale" query, and an unquoted `null` in a tag list reaches consumers as a None.
VALUE_SHAPES = (
    ("id", re.compile(r"[a-z0-9_]+"), "lowercase letters, digits and underscores"),
    ("topic", re.compile(r"[a-z0-9_-]+(/[a-z0-9_-]+)*"), "lowercase words separated by /"),
    ("measured_on", re.compile(r"\d{4}-\d{2}-\d{2}"), "a YYYY-MM-DD date"),
)
TAG = re.compile(r"[a-z0-9-]+")

# Patterns that must never appear in an entry. These look for the SHAPE of a credential,
# not for any particular secret, so a new secret is caught by the same rule.
SECRET_PATTERNS = (
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer token", re.compile(r"(?i)\b(authorization\s*[:=]\s*(bearer\s+)?|bearer\s+)[A-Za-z0-9._\-]{20,}")),
    ("azure devops PAT", re.compile(r"\b[a-z0-9]{52}\b")),
    ("password assignment", re.compile(r"(?i)\b(password|passwd|secret|token|api[_-]?key)\s*[:=]\s*[\x27\"]?[^\s\x27\"]{12,}")),
    ("long base64 blob", re.compile(r"\b[A-Za-z0-9+/]{120,}={0,2}\b")),
)


def _denylist(root: pathlib.Path) -> list[str]:
    """Estate-specific words that tier 0 and tier 1 entries must not contain.

    The file is data, not code, so adopting this repository elsewhere means editing one
    list rather than editing the checker.
    """
    path = root / "schema" / "deny-terms.txt"
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text().splitlines()
            if line.strip() and not line.startswith("#")]


def check(root: pathlib.Path) -> list[str]:
    """Return a list of problems. Empty list means the brain is publishable."""
    problems: list[str] = []
    try:
        entries = model.load(root)
    except ValueError as exc:
        return [str(exc)]

    seen: dict[str, pathlib.Path] = {}
    claims: dict[str, str] = {}
    deny = _denylist(root)

    for entry in entries:
        where = entry.path.relative_to(root)

        if entry.path.stem != entry.id:
            problems.append(f"{where}: filename does not match id {entry.id!r}")
        if entry.id in seen:
            problems.append(f"{where}: duplicate id {entry.id!r}, also in {seen[entry.id]}")
        seen[entry.id] = where

        for field, pattern, expected in VALUE_SHAPES:
            value = getattr(entry, field)
            if value and not pattern.fullmatch(value):
                problems.append(f"{where}: {field} {value!r} must be {expected}")
        for tag in entry.tags:
            if not isinstance(tag, str) or not TAG.fullmatch(tag):
                problems.append(f"{where}: tag {tag!r} must be a lowercase word - quote it if "
                                f"YAML would read it as something else")

        if entry.kind not in model.KINDS:
            problems.append(f"{where}: kind {entry.kind!r} not in {model.KINDS}")
        if entry.tier not in model.TIERS:
            problems.append(f"{where}: tier {entry.tier!r} not in {model.TIERS}")
        if entry.status not in model.STATUSES:
            problems.append(f"{where}: status {entry.status!r} not in {model.STATUSES}")

        sections = entry.sections
        for required in model.SECTIONS:
            if not sections.get(required):
                problems.append(f"{where}: missing or empty section '## {required}'")

        # A claim that restates its own title teaches nothing beyond the index.
        if entry.claim() and entry.claim().rstrip(".").lower() == entry.title.rstrip(".").lower():
            problems.append(f"{where}: '## Claim' only restates the title")

        normalised = " ".join(entry.claim().lower().split())
        if normalised and normalised in claims:
            problems.append(f"{where}: identical claim to {claims[normalised]} - merge them")
        claims[normalised] = str(where)

        text = entry.body
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                problems.append(f"{where}: looks like a {label} - entries never carry credentials")

        if entry.tier in (0, 1):
            hits = sorted({term for term in deny if re.search(rf"(?i)\b{re.escape(term)}\b", text)})
            if hits:
                problems.append(
                    f"{where}: tier {entry.tier} must be readable outside its origin, "
                    f"found estate term(s): {', '.join(hits)}")

    known = {e.id for e in entries}
    for entry in entries:
        for dead in entry.supersedes:
            if dead in known and dead != entry.id:
                superseded = next(e for e in entries if e.id == dead)
                if superseded.status != "superseded":
                    problems.append(
                        f"{entry.path.relative_to(root)}: supersedes {dead!r}, "
                        f"but that entry is still status: active")
    return problems
