---
id: environment_belongs_to_the_process
title: Environment and working directory belong to a process, not to the session
kind: memory
tier: 0
topic: tooling/execution
status: active
measured_on: 2026-10-09
tags: [environment, processes, state, tooling]
supersedes: []
source_ids: [a_umask_and_any_process_scoped_setting_does_not_survive_a_kernel_revival_read_it, a_umask_is_captured_at_process_creation_it_is_not_retroactive_and_the_files_you_, umask_is_per_process_and_does_not_survive_kernel_revival]
---

## Claim
Treat environment variables, working directory and shell settings as per-process state. Set them in the same invocation that uses them, or set them in the parent that spawns the process. Do not assume a variable exported in one command is visible to the next, and name the directory a command needs rather than relying on where you think you are.

## Why
Each invocation gets a copy of its parent's environment at creation time, so changes made inside one process die with it and changes made after a child starts never reach it. The resulting failures look intermittent because they depend on which process ran where, and a command that worked interactively can fail identically-written in a script. Commands that silently use a default when a variable is missing turn this into a wrong answer rather than an error.

## Apply when
- a command depends on a variable, credential or path setting
- a command works when typed but fails when scripted
- setting a variable in one step and using it in another
- a tool silently falls back to a default when a setting is absent
- handing a command to another agent or machine

## Evidence
A time-formatting invocation produced correct output only when an environment variable happened to be set in that same process; copied without its prefix, it printed local time carrying a marker that claimed otherwise, four hours wrong, with no error.
