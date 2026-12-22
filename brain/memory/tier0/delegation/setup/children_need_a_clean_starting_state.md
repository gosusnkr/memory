---
id: children_need_a_clean_starting_state
title: Give a delegate a clean, explicit starting state
kind: memory
tier: 0
topic: delegation/setup
status: active
measured_on: 2026-10-09
tags: [delegation, environment, setup, hand-offs]
supersedes: []
source_ids: [a_sub_agent_reading_your_dirty_worktree_will_report_your_own_fix_as_the_base_sta, concurrent_agents_must_not_share_one_git_working_tree, evidence_hygiene_never_read_code_state_from_shared_working_trees_pin_to_origin_m, know_whether_your_tree_is_a_clone_or_a_linked_git_worktree_before_claiming_you_p, never_read_qanas_code_state_from_the_shared_working_trees_pin_evidence_to_a_comm]
---

## Claim
Before handing work to another agent or job, make the starting state explicit: which revision, which directory, which environment, what is already modified there. Do not hand over a workspace with uncommitted changes without saying so. If a delegate must share your workspace, say exactly which parts are yours.

## Why
A delegate cannot see the history of your workspace, so it reads local modifications as the committed truth and builds on them. The resulting work is correct against a state nobody else has, and the error only appears when the two states are reconciled, by which time both sides have done work. Shared mutable workspaces also make concurrent edits look like someone else's defect.

## Apply when
- spawning a subagent or worker that will operate on a repository or directory
- deciding whether to hand work to another agent rather than do it yourself
- your workspace has uncommitted or experimental changes
- two agents may edit the same tree
- handing over a job that will be measured against a baseline
- a delegate reports results you cannot reproduce

## Evidence
A worker was given a tree that already contained its parent's uncommitted edits. It measured against that state, and the comparison it produced described a base nobody else could reproduce.
