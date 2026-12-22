"""brainctl - the one command for validating, inspecting and exporting the brain."""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

from . import model, validate
from .adapters import ADAPTERS, claude_code, prime

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _root(args) -> pathlib.Path:
    return pathlib.Path(args.root).resolve()


def cmd_validate(args) -> int:
    problems = validate.check(_root(args))
    for problem in problems:
        print(f"FAIL {problem}")
    if problems:
        print(f"\n{len(problems)} problem(s)")
        return 1
    entries = model.load(_root(args))
    print(f"OK {len(entries)} entries, no problems")
    return 0


def cmd_stats(args) -> int:
    entries = model.load(_root(args))
    by_tier: dict[int, int] = {}
    by_topic: dict[str, int] = {}
    for entry in entries:
        by_tier[entry.tier] = by_tier.get(entry.tier, 0) + 1
        by_topic[entry.topic] = by_topic.get(entry.topic, 0) + 1
    print(f"entries      {len(entries)}")
    print("by tier      " + ", ".join(f"tier {t}: {n}" for t, n in sorted(by_tier.items())))
    print(f"sources kept {sum(len(e.source_ids) for e in entries)}")
    print("topics")
    for topic, count in sorted(by_topic.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {count:3d}  {topic}")
    return 0


def cmd_export(args) -> int:
    entries = model.load(_root(args))
    tiers = tuple(int(t) for t in args.tiers.split(","))
    target = pathlib.Path(args.out).expanduser()
    if args.adapter == prime.NAME:
        summary = prime.render(entries, target, tiers)
        if args.agents_md:
            rules = prime.render_agents_md(entries, pathlib.Path(args.agents_md).expanduser(), tiers)
            summary["rules"] = rules["rules"]
            summary["rules_target"] = rules["target"]
    elif args.adapter == claude_code.NAME:
        summary = claude_code.render(entries, target, tiers)
        if args.skills:
            skills = claude_code.render_skills(entries, pathlib.Path(args.skills).expanduser())
            summary["skills"] = skills["skills"]
            summary["skills_target"] = skills["target"]
    else:
        print(f"unknown adapter {args.adapter!r}; known: {', '.join(ADAPTERS)}")
        return 2
    print(json.dumps(summary, indent=1))
    return 0


def cmd_import(args) -> int:
    """Pull a harness's own entries out for curation. Writes JSON, never brain/ files."""
    items = prime.ingest(pathlib.Path(args.state).expanduser(), tier=args.tier)
    out = pathlib.Path(args.out).expanduser()
    out.write_text(json.dumps(items, indent=1))
    print(f"{len(items)} entries written to {out} - curate them per docs/CURATION.md before adding")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="brainctl", description=__doc__)
    parser.add_argument("--root", default=str(ROOT), help="repository root (default: this checkout)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("validate", help="run every CI check").set_defaults(func=cmd_validate)
    sub.add_parser("stats", help="what is in the brain").set_defaults(func=cmd_stats)

    export = sub.add_parser("export", help="render the brain into a harness")
    export.add_argument("--adapter", required=True, choices=sorted(ADAPTERS))
    export.add_argument("--out", required=True, help="target file for this adapter")
    export.add_argument("--tiers", default="0,1", help="comma separated tiers (default 0,1)")
    export.add_argument("--skills", help="claude-code only: .claude/skills directory")
    export.add_argument("--agents-md", help="prime only: also render prompt entries to this AGENTS.md")
    export.set_defaults(func=cmd_export)

    imp = sub.add_parser("import", help="extract a harness's entries for curation")
    imp.add_argument("--state", required=True, help="path to harness_state.json")
    imp.add_argument("--out", required=True, help="JSON file to write")
    imp.add_argument("--tier", type=int, default=2)
    imp.set_defaults(func=cmd_import)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
