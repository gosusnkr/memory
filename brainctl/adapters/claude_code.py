"""Claude Code adapter - the second implementation, and the proof of portability.

Claude Code reads a CLAUDE.md from the project root and skills from .claude/skills/<name>/SKILL.md.
Neither has a memory store, so tier 0 and tier 1 entries are rendered as a single briefing file
grouped by topic, with the claim leading and the mechanism underneath.

A format is only portable once a second consumer reads it. That is this file's whole purpose:
it shares nothing with the Prime adapter except the Entry model.
"""
from __future__ import annotations

import pathlib

from .. import model

NAME = "claude-code"
MARK_START = "<!-- agent-brain:start -->"
MARK_END = "<!-- agent-brain:end -->"

HEADER = """## Working rules from the agent brain

These are evidence-backed lessons, each one earned by a measured failure or a repeated
success. They are generated - edit them in the agent-brain repository, not here.
"""


def _entry_md(entry: model.Entry) -> str:
    sections = entry.sections
    lines = [f"**{entry.title}**", "", sections.get("Claim", "").strip()]
    if sections.get("Why"):
        lines += ["", f"*Why:* {' '.join(sections['Why'].split())}"]
    if sections.get("Apply when"):
        triggers = [l.strip('-* ').strip() for l in sections["Apply when"].splitlines() if l.strip()]
        if triggers:
            lines += ["", "*Apply when:* " + "; ".join(triggers)]
    return "\n".join(lines)


def render(entries: list[model.Entry], target: pathlib.Path, tiers=(0, 1)) -> dict:
    """Write or update the agent-brain block inside a CLAUDE.md. Returns a summary.

    Anything the project wrote outside the markers is preserved untouched - a generated file
    that eats a human's notes would be used once and then deleted.
    """
    chosen = [e for e in entries if e.tier in tiers and e.status == "active"]
    by_topic: dict[str, list[model.Entry]] = {}
    for entry in sorted(chosen, key=lambda e: (e.topic, e.id)):
        by_topic.setdefault(entry.topic, []).append(entry)

    blocks = [HEADER]
    for topic, items in by_topic.items():
        blocks.append(f"### {topic}")
        blocks.extend(_entry_md(e) for e in items)
    block = MARK_START + "\n" + "\n\n".join(blocks).strip() + "\n" + MARK_END

    existing = target.read_text() if target.exists() else ""
    if MARK_START in existing and MARK_END in existing:
        head, rest = existing.split(MARK_START, 1)
        _, tail = rest.split(MARK_END, 1)
        text = head + block + tail
    else:
        text = (existing.rstrip() + "\n\n" if existing.strip() else "") + block + "\n"

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    return {"adapter": NAME, "written": len(chosen), "topics": len(by_topic), "target": str(target)}


def render_skills(entries: list[model.Entry], skills_dir: pathlib.Path) -> dict:
    """Skill entries become .claude/skills/<id>/SKILL.md, which Claude Code loads on demand."""
    written = 0
    for entry in entries:
        if entry.kind != "skill" or entry.status != "active":
            continue
        out = skills_dir / entry.id / "SKILL.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f"---\nname: {entry.id}\ndescription: {entry.title}\n---\n\n{entry.body.strip()}\n")
        written += 1
    return {"adapter": NAME, "skills": written, "target": str(skills_dir)}
