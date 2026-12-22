---
id: make_the_safe_path_the_default
title: A rule that depends on remembering will be broken; change the default
kind: memory
tier: 0
topic: tooling/defaults
status: active
measured_on: 2026-10-09
tags: [defaults, process, automation, reliability]
supersedes: []
source_ids: [a_rule_scoped_to_where_you_were_caught_is_not_a_rule, defaults_beat_discipline_the_only_worker_who_broke_the_rule_was_the_one_who_had_, git_add_dash_a_with_pathspec_is_safe_but_the_form_gets_copied, git_init_git_add_a_in_a_shared_directory_destroys_first_authorship_for_every_fil, git_worktree_symlinked_node_modules_gets_staged_by_git_add_a, in_a_shared_directory_commit_your_own_work_with_explicit_paths_and_your_own_iden, protection_that_comes_from_a_typed_default_is_not_care_name_paths_in_git_add_and, qanas_reports_git_first_authorship_destroyed_by_a0c0047]
---

## Claim
When a correctness rule depends on a person remembering it at the right moment, move it into the default: make the tool emit the right thing, make the unsafe form require an explicit flag, or make a check fail. Validate the new default on the commonest real case. One enforced default beats any number of restated conventions.

## Why
A convention is applied by whoever is under the most time pressure, which is when it is least likely to be remembered, and its failures are silent. Defaults act without attention and leave a visible trace when bypassed, so they fail loudly instead of quietly. This also explains why repeating the rule does not work: the people breaking it already agree with it.

## Apply when
- the same mistake has now happened more than twice
- a convention has to be restated to each new participant
- a safe form and an unsafe form are equally easy to type
- correctness depends on noticing something at a busy moment
- writing a shared helper others will use

## Evidence
After hand-typed timestamps were measured drifting up to 19 minutes, the durable fix was not an instruction to be careful: it was a helper that emits the whole stamp and a check that flags round-minute labels. Conventions announced in a shared directory during the same session were still being broken hours later by people who agreed with them.

## Anti-pattern
Responding to a repeated failure by restating the rule more firmly.
