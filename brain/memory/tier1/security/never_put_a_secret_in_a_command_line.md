---
id: never_put_a_secret_in_a_command_line
title: "Never pass a secret as a command-line argument"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-09
tags: [secrets, processes, hygiene, shell]
supersedes: []
source_ids: [secret_in_argv_is_broadcast_via_proc_cmdline, never_pass_a_secret_on_a_command_line_read_it_in_process, a_secret_scanner_finds_leaked_secrets_not_stored_ones_and_an_argv_exposure_is_un]
---

## Claim
Command-line arguments are readable by every local process for the lifetime of the process, and they are recorded in shell history, process listings, and job logs. Pass credentials through the environment, a file descriptor, standard input, or a client library that reads them in-process - never as an argument, including inside search commands used to hunt for leaks.

## Why
An argument list is public process metadata, not private memory. The exposure happens at execution time and cannot be undone by any later permission change, deletion, or scrub: anyone who was watching already has the value. Search commands are the common accident, because the obvious way to look for a secret is to put the secret in the search pattern.

## Apply when
- Invoking a tool that needs a token, password, or key
- Searching the filesystem for a credential to check whether it leaked
- Writing a deployment or maintenance script that handles secrets
- Reviewing a job definition that interpolates a secret into a command

## Evidence
Measured on a shared machine: a credential audit was caught running a recursive search whose pattern was a live administrator token with over half an hour of validity left, visible to every concurrent process - the audit committed the exposure it had been asked to find. A separate sweep found a 64-character client secret passed as an argument, which no token-shape scan could see and which no later permission change could remedy.

## Anti-pattern
Deciding that a file permission fix remedies an argument-list exposure.
