---
id: reachable_is_not_intact
title: "A merge that is reachable is not a merge that survived: verify content in the merged tree"
kind: memory
tier: 1
topic: review
status: active
measured_on: 2026-10-08
tags: [git, merges, verification, auditing]
supersedes: []
source_ids: [is_ancestor_proves_a_commit_is_reachable_not_that_its_changes_survived_the_merge, is_ancestor_proves_reachability_not_survival_verify_a_merge_with_a_token_census_, merged_is_not_merged_intact_verify_the_ref_the_parents_and_an_empty_diff_against, verify_a_merge_in_the_merged_tree_parents_count_numstat_and_a_token_census_you_p]
---

## Claim
Ancestry proves a commit is in the history, not that its changes are still in the files. A later merge that copies whole files from a stale tree removes your lines without any conflict. Verify a merge by reading the merged tree: diff your branch head against it, count the parents, and check for tokens you predicted would be there.

## Why
Version control resolves content, not intent. If a branch was prepared by copying a file instead of merging it, the copy is a legitimate change to every line it overwrites, so there is nothing to conflict with. Ancestry still holds, because your commit really is in the graph; only the file content disagrees.

## Apply when
- After a merge into a shared branch where others merged recently
- Confirming that a change is in a release
- Any protocol built on "is my commit an ancestor of the branch?"
- Reviewing a branch that was synced by copying files

## Evidence
Measured: a team built its whole merge-handover protocol on an ancestry check. One pull request had prepared its branch by copying a whole file from a tree several merges behind, so a later merge silently reverted 254 lines belonging to three people while every ancestry check kept returning yes. The replacement check was a diff of the branch head against the merged tree plus a census of tokens predicted in advance.
