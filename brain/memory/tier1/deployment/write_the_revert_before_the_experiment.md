---
id: write_the_revert_before_the_experiment
title: "Write the revert first, change one setting, and define the pass condition as a transition"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-08
tags: [experiments, configuration, rollback, method]
supersedes: []
source_ids: [pass_condition_as_transition_and_revert_file_before_config_experiment]
---

## Claim
Before changing shared configuration to test a hypothesis, record the current state verbatim to a file, including any revision identifier. Change exactly one subject, and state in advance what transition counts as a pass - a state that changes - rather than a state that is already true.

## Why
Shared configuration has no undo, and the state you need to restore is only knowable before the change. Changing a whole family at once makes the result unattributable. A pass condition stated as a static state is satisfiable by the pre-existing condition, so the experiment cannot fail, and the setting stays changed on the strength of a result that proves nothing.

## Apply when
- Changing a shared pipeline, queue, pool, or environment setting to test a theory
- An experiment that touches a system other people depend on
- Defining what result would confirm the hypothesis
- You cannot name what you would restore if the change is wrong

## Evidence
Measured during a queue-configuration experiment: the procedure adopted was to record the configuration block verbatim with its revision number to a file first (no revert file, no experiment), change one definition rather than the family, and require an observed transition as the pass condition.
