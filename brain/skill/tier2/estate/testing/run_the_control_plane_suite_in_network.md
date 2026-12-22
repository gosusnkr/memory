---
id: run_the_control_plane_suite_in_network
title: "Run the control-plane suite against Postgres from inside the control network"
kind: skill
tier: 2
topic: estate/testing
status: active
measured_on: 2026-11-19
tags: [testing, docker, postgres, control-plane]
supersedes: []
source_ids: [tm-phase0-tooling-lessons, threat_machina_test_counts_and_durable_suite]
---

## Claim
Postgres is unpublished by design, so the database half of the control-plane suite cannot run
from the host. Run it in a throwaway container on `threat-machina-control_default`, with the
repository mounted at the same absolute path and the venv's site-packages on `PYTHONPATH`:

```bash
REPO=/home/vmmispadmin/Threat_Machina
set -a; . "$REPO/deploy/control-plane/.env"; set +a
sudo -n docker run --rm --network threat-machina-control_default \
  -v "$REPO:$REPO" -w "$REPO/apps/control-plane" \
  -e TM_CP_STORE=postgres \
  -e TM_CP_TEST_DATABASE_URL="postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@threat-machina-control-postgres:5432/tm_control_test" \
  -e PYTHONPATH="$REPO/apps/control-plane/.venv/lib/python3.12/site-packages:$REPO/apps/control-plane/src:$REPO/packages/contracts/src" \
  python:3.12-slim-bookworm python -m pytest -q
```

## Why
The repository must be mounted at its own absolute path because the venv's scripts and
`.pth` files record absolute paths. The container's own `python` runs the tests: the venv's
`bin/python` is a symlink to the host interpreter and does not resolve inside the container,
so `PYTHONPATH` supplies the packages instead of activation. The database is addressed by
container name because it has no host port. Running without this recipe skips the
database-backed cases, and those are exactly the ones that catch store divergence.

## Apply when
- declaring any control-plane work package done
- a suite run reports a large number of skips
- checking whether a change broke the SQL store rather than the in-memory one
- quoting a control-plane test count

## Evidence
Measured 2026-11-19: this exact command returned `319 passed` in 22 seconds. Mounting
`/usr/lib/python3.12` into the container, which earlier notes called necessary, is not
required - the image's own 3.12 stdlib works.
