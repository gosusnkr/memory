---
id: shell_text_is_executable
title: "Text handed to a shell is code: give it no room to be interpreted"
kind: memory
tier: 0
topic: tooling/execution
status: active
measured_on: 2026-10-09
tags: [shell, quoting, tooling, safety]
supersedes: []
source_ids: [a_command_built_inline_above_a_subprocess_call_is_a_command_nobody_can_assert_on, backticks_in_bash_double_quoted_commit_messages_execute, shell_embedded_python_sql_pass_as_base64]
---

## Claim
Build commands so that data cannot be read as syntax: quote every interpolated value, prefer argument lists or an explicit interpreter over string concatenation, and write long or multi-line content to a file instead of embedding it in a command. Check what a construct means to the shell before using it as a convenience.

## Why
A shell applies expansion, splitting, globbing and substitution to everything it receives, and it cannot distinguish your data from your instructions, so a value containing a special character becomes part of the program. The failure is content-dependent and therefore intermittent: the same command works for a hundred inputs and corrupts the hundred-and-first. Writing content to a file removes the interpretation step entirely.

## Apply when
- interpolating a value, path or message into a command
- embedding multi-line or user-supplied text in a shell invocation
- a command works for most inputs but fails strangely on some
- using a shell loop or redirection as a quick convenience
- generating commands programmatically for someone else to run

## Evidence
Repeated across one session: messages and paths interpolated unquoted into shell commands changed meaning when they contained quotes, backticks or dollar signs, and the corruption appeared only for the inputs that happened to contain them.

## Anti-pattern
Trusting that a value is safe because it looked safe the last time.
