---
id: verify_worker_containment
title: "Prove the worker is still contained after any compose or image change"
kind: skill
tier: 2
topic: estate/containment
status: active
measured_on: 2026-11-19
tags: [containment, worker, verification, docker]
supersedes: []
source_ids: [tm-phase0-tooling-lessons]
---

## Claim
Run the containment suite with a worker token, from the repository root:

```bash
set -a; . ~/.env; set +a
TM_WORKER_TOKEN="$TM_CP_TOKEN_WORKER" sudo -nE deploy/worker/verify-containment.sh
```

Expect `passed: 44, failed: 0`. Without the token it reports 43 passed and one skip, which is
a weaker result, not an equal one. Run the ingress checks the same way with
`sudo -n deploy/ingress/verify.sh`, which reports `passed 17, failed 0`.

## Why
`sudo -E` is needed because the token is exported in the caller's environment and sudo
otherwise strips it; the token exists so the suite can attempt a real authenticated call
rather than only observing that the worker is isolated. The suite includes a falsifiable
section that fails when the containment is removed, which is why its result is evidence and
not a formality. The ingress suite asserts that the ingress is not attached to the control
network - that separation is deliberate.

## Apply when
- after editing the worker compose file, Dockerfile, or capabilities
- after changing any network declaration in a deployment file
- before reporting the containment posture to the user
- refreshing the verification baseline

## Evidence
Measured 2026-11-19: 44 passed, 0 failed with the token; ingress 17 passed, 0 failed, with
`ingress not on control network: absent` among them.
