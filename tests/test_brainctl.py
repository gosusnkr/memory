"""Tests for brainctl. They check the rules that protect the brain, not the plumbing."""
from __future__ import annotations

import json
import pathlib

import pytest

from brainctl import model, validate
from brainctl.adapters import claude_code, prime

ROOT = pathlib.Path(__file__).resolve().parent.parent

GOOD = """---
id: sample_rule
title: A sample rule that states something
kind: memory
tier: 0
topic: evidence
status: active
measured_on: 2026-10-27
tags: [sample]
---

## Claim
State the rule so an agent can act on it.

## Why
Because the mechanism is what makes the rule true.

## Apply when
- the situation arises

## Evidence
Measured once while testing this repository.
"""


def write(tmp_path: pathlib.Path, name: str, text: str) -> pathlib.Path:
    path = tmp_path / "brain" / "memory"
    path.mkdir(parents=True, exist_ok=True)
    target = path / name
    target.write_text(text)
    return target


def test_the_repository_itself_validates():
    assert validate.check(ROOT) == []


def test_parse_round_trips(tmp_path):
    write(tmp_path, "sample_rule.md", GOOD)
    entry = model.load(tmp_path)[0]
    assert entry.id == "sample_rule"
    assert entry.claim().startswith("State the rule")
    assert model.parse(entry.path) == entry


def test_a_filename_that_disagrees_with_its_id_is_a_failure(tmp_path):
    write(tmp_path, "other_name.md", GOOD)
    assert any("filename does not match id" in p for p in validate.check(tmp_path))


def test_a_missing_section_is_a_failure(tmp_path):
    write(tmp_path, "sample_rule.md", GOOD.replace("## Why\nBecause the mechanism is what makes the rule true.\n", ""))
    assert any("## Why" in p for p in validate.check(tmp_path))


def test_two_entries_with_the_same_claim_must_be_merged(tmp_path):
    write(tmp_path, "sample_rule.md", GOOD)
    write(tmp_path, "sample_rule_two.md", GOOD.replace("sample_rule", "sample_rule_two"))
    assert any("identical claim" in p for p in validate.check(tmp_path))


@pytest.mark.parametrize("secret", [
    "Authorization: Bearer abcdefghijklmnopqrstuvwxyz012345",
    "password: hunter2hunter2hunter2",
    "-----BEGIN RSA PRIVATE KEY-----",
])
def test_a_credential_shaped_string_fails_the_brain(tmp_path, secret):
    write(tmp_path, "sample_rule.md", GOOD.replace("Measured once while testing this repository.", secret))
    assert any("credential" in p for p in validate.check(tmp_path))


def test_tier_zero_may_not_carry_estate_terms(tmp_path):
    (tmp_path / "schema").mkdir()
    (tmp_path / "schema" / "deny-terms.txt").write_text("acmecorp\n")
    write(tmp_path, "sample_rule.md", GOOD.replace("Measured once", "Measured at AcmeCorp once"))
    assert any("estate term" in p for p in validate.check(tmp_path))


def test_tier_two_may_carry_estate_terms(tmp_path):
    (tmp_path / "schema").mkdir()
    (tmp_path / "schema" / "deny-terms.txt").write_text("acmecorp\n")
    write(tmp_path, "sample_rule.md",
          GOOD.replace("tier: 0", "tier: 2").replace("Measured once", "Measured at AcmeCorp once"))
    assert validate.check(tmp_path) == []


def test_prime_export_replaces_only_what_this_repository_owns(tmp_path):
    write(tmp_path, "sample_rule.md", GOOD)
    state = tmp_path / "harness_state.json"
    state.write_text(json.dumps({"entries": {"memory": {
        "written_by_the_agent": {"id": "written_by_the_agent", "metadata": {}},
        "stale_brain_entry": {"id": "stale_brain_entry", "metadata": {"owner": prime.OWNER}},
    }}}))

    summary = prime.render(model.load(tmp_path), state)
    memories = json.loads(state.read_text())["entries"]["memory"]

    assert summary["written"] == 1 and summary["replaced"] == 1
    assert "written_by_the_agent" in memories, "a memory the agent wrote must survive a sync"
    assert "stale_brain_entry" not in memories
    assert "sample_rule" in memories


def test_claude_code_export_preserves_text_outside_the_markers(tmp_path):
    write(tmp_path, "sample_rule.md", GOOD)
    target = tmp_path / "CLAUDE.md"
    target.write_text("# Project notes a human wrote\n")

    claude_code.render(model.load(tmp_path), target)
    first = target.read_text()
    claude_code.render(model.load(tmp_path), target)

    assert "# Project notes a human wrote" in target.read_text()
    assert target.read_text() == first, "a second export must be a no-op, not an append"
    assert "A sample rule that states something" in first


def test_import_skips_entries_this_repository_already_owns(tmp_path):
    state = tmp_path / "harness_state.json"
    state.write_text(json.dumps({"entries": {"memory": {
        "theirs": {"title": "Theirs", "content": "x", "path": "general", "metadata": {}},
        "ours": {"title": "Ours", "content": "x", "path": "general", "metadata": {"owner": prime.OWNER}},
    }}}))
    items = prime.ingest(state)
    assert [i["id"] for i in items] == ["theirs"]


def test_an_unknown_front_matter_key_is_reported(tmp_path):
    """`tag:` for `tags:` parses, drops the value, and is invisible without this check."""
    write(tmp_path, "sample_rule.md", GOOD.replace("tags: [sample]", "tag: sample"))
    assert any("unknown key(s) tag" in p for p in validate.check(tmp_path))


def test_a_tag_yaml_read_as_a_bare_null_is_a_failure(tmp_path):
    """`tags: [api, null]` reaches every consumer as a None. It must be quoted."""
    write(tmp_path, "sample_rule.md", GOOD.replace("tags: [sample]", "tags: [sample, null]"))
    assert any("tag None" in p for p in validate.check(tmp_path))


def test_a_free_text_measured_on_is_a_failure(tmp_path):
    write(tmp_path, "sample_rule.md", GOOD.replace("measured_on: 2026-10-27", "measured_on: last week"))
    assert any("measured_on" in p for p in validate.check(tmp_path))


def test_a_topic_may_contain_a_hyphen(tmp_path):
    """Half the repository lives under topics like api-design; the rule must allow them."""
    write(tmp_path, "sample_rule.md", GOOD.replace("topic: evidence", "topic: api-design"))
    assert validate.check(tmp_path) == []


def test_an_unquoted_colon_in_a_title_is_reported_not_crashed(tmp_path):
    write(tmp_path, "sample_rule.md", GOOD.replace(
        "title: A sample rule that states something",
        "title: A sample rule: it has a colon in it"))
    problems = validate.check(tmp_path)
    assert any("not valid YAML" in p for p in problems)


def test_agents_md_render_is_idempotent_and_preserves_outside_text(tmp_path):
    """The context file is rewritten between markers, never appended to."""
    entries = model.load(ROOT)
    target = tmp_path / "AGENTS.md"
    target.write_text("# My own notes\n\nkeep me\n")

    first = prime.render_agents_md(entries, target)
    assert first["rules"] >= 1
    after_first = target.read_text()
    assert "keep me" in after_first
    assert after_first.count(prime.MARKER_START) == 1

    prime.render_agents_md(entries, target)
    assert target.read_text() == after_first


def test_agents_md_carries_prompt_entries_not_memories(tmp_path):
    """Memories belong in the ranked digest; only standing rules go in the context file."""
    entries = model.load(ROOT)
    target = tmp_path / "AGENTS.md"
    prime.render_agents_md(entries, target)
    rendered = target.read_text()

    prompts = [e for e in entries if e.kind == "prompt" and e.tier in (0, 1)]
    assert prompts, "the repository must ship at least one standing rule"
    for entry in prompts:
        assert entry.title in rendered
    memory_titles = [e.title for e in entries if e.kind == "memory"]
    assert not any(title in rendered for title in memory_titles)
