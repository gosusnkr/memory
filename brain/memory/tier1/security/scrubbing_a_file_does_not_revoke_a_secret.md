---
id: scrubbing_a_file_does_not_revoke_a_secret
title: "Removing a secret from a file does not remove it from history, and rotation is the only remedy"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-09
tags: [secrets, git, incident-response, rotation]
supersedes: []
source_ids: [scrubbing_a_secret_from_a_file_does_not_remove_it_from_git_history_and_a_control, never_put_a_literal_credential_in_a_throwaway_script_in_a_shared_directory_someb, when_a_file_crosses_a_publication_boundary_re_grep_at_the_move_and_grep_for_the_]
---

## Claim
Treat any secret that was ever committed, logged, or written to a shared location as compromised: rotate it first, then clean up. A current-state search proves nothing about history, and a control measurement taken after a cleanup measures the repair rather than the defect.

## Why
Version control, backups, caches, and log aggregators keep copies the working tree does not show. Deleting the visible instance changes only the surface that everyone checks, which converts an unremedied exposure into a confident all-clear. Timing matters too: a clean result right after someone else's cleanup commit says nothing about the window when the value was readable.

## Apply when
- Responding to a report of a committed credential
- A search for a reported secret comes back empty
- Moving a file across a publication boundary
- Writing a throwaway script that holds a credential in a shared directory

## Evidence
Measured: a report of a plaintext organisation-wide token in an untracked script was nearly refuted by a current-state search that returned zero. Checking when the file last changed showed a cleanup commit had landed shortly before, so the zero described the repair, not the incident; the value was still live and still in history. In the same estate a literal credential in a throwaway script in a shared directory was committed by someone else's bulk add.
