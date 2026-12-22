---
id: never_write_a_secret_where_it_can_be_read
title: Keep secret values out of everything that gets stored, logged or shared
kind: memory
tier: 0
topic: tooling/secrets
status: active
measured_on: 2026-10-27
tags: [secrets, hygiene, tooling, safety]
supersedes: []
source_ids: [a_token_shaped_string_is_not_an_exposed_credential_decode_the_payload_before_you, grep_for_eyj_is_not_a_credential_test_decode_exp, hunt_a_secret_by_its_hash_or_a_short_prefix_never_by_its_value_otherwise_the_aud, never_end_a_repl_cell_with_a_secret_expression, never_pass_a_secret_on_a_command_line_read_it_in_process, never_put_a_literal_credential_in_a_throwaway_script_in_a_shared_directory_someb, run_a_credential_literal_sweep_of_disk_before_you_report_done_the_memo_does_not_, secret_in_argv_is_broadcast_via_proc_cmdline]
---

## Claim
Record where a secret lives, never its value. Resolve credentials at use time from the designated store or the environment; keep them out of notes, memory, reports, commit contents, command lines and error messages. If a value has been exposed, treat it as compromised and rotate it rather than deleting the copy you found.

## Why
A secret written anywhere durable is copied by every mechanism that touches the medium — backups, logs, history, summaries, shells — so the number of copies grows without anybody deciding to make one, and you cannot enumerate them later. Deletion therefore removes evidence rather than exposure, which is why rotation is the only action that actually changes the state.

## Apply when
- handling a token, password, key or connection string
- writing notes, memories or a report that mention a credential
- passing a credential to a command or a child process
- a secret has appeared in output, history, or a file
- deciding where a credential should live, or where to store a token, key or password

## Evidence
Standing operating rule in a long-running environment: secret values are never written into memory; only the location is recorded. Pipeline secrets come from the deployment system's own variable store; local work resolves them from a vault or the environment. A secret in a file is possible but should not be the usual case.

## Anti-pattern
Deleting a leaked value and considering the problem closed.
