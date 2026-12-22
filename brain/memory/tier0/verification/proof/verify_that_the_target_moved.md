---
id: verify_that_the_target_moved
title: "An action is not proven by its own exit code: verify the target moved"
kind: memory
tier: 0
topic: verification/proof
status: active
measured_on: 2026-10-06
tags: [verification, proof, side-effects, reporting]
supersedes: []
source_ids: [a_command_that_reports_by_exit_code_or_by_silence_collapses_three_states_into_on, a_control_action_is_not_proven_by_its_own_exit_code, ado_pr_complete_patch_200_is_not_a_merge, know_whether_your_tree_is_a_clone_or_a_linked_worktree_before_claiming_you_pushe, merged_is_not_merged_intact_verify_the_ref_the_parents_and_an_empty_diff_against, push_proof_a_ref_count_is_blind_to_an_updated_ref_rev_parse_the_branch_in_the_de]
---

## Claim
Prove an action by reading the thing it was supposed to change, from the side that owns it. The strongest cheap form is absent-then-present: show the target lacking the change, act, then show it carrying the change. A success message, a green status or a zero exit code is a claim by the actor about itself.

## Why
The component reporting success and the component holding the result are different systems, and the report is written before, or independently of, the result being durable. Failures at the boundary therefore produce confident success messages, and counts of things on the far side can be blind to an update that does not change the count. Reading the target closes the loop that the exit code only claims to have closed.

## Apply when
- after a push, deploy, write, migration or configuration change
- a tool reports success for work you cannot see
- proving that a change reached a shared destination
- a count is being used to prove something arrived
- reporting completion to someone who will act on it
- After any write to a system you do not control
- Publishing a branch, completing a pull request, or triggering a deployment
- A control step reports success but the symptom persists

## Evidence
Four cases in one day: a component reported that a scanner had not responded while the scanner was running and produced 212 results; another reported that results were not stored when all 188 had persisted and the failure was a client timeout. In a push verification, a count of references in the destination was blind to an updated reference; resolving the branch in the destination settled it.

Also measured, in engineering practice: Measured four times in one day in four different subsystems. A pull-request completion request returned 200 with a body saying the request was still active; the branch reference did not move for two minutes and the real tell was a separate completion field. The adopted house standard for publishing a branch was to read the reference in the destination before the push (expect absent) and after (expect the intended tip), one line each side.

## Anti-pattern
Reporting 'done' on the strength of the command's own output.
