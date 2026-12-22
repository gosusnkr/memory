---
id: merged_is_not_serving_is_not_configured
title: "Merged is not serving, and serving is not configured"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-07
tags: [deployment, verification, configuration, runtime]
supersedes: []
source_ids: [merged_is_not_serving_has_a_twin_serving_is_not_configured, verify_from_the_box_not_the_build_badge_and_built_but_not_serving_is_a_real_stat, an_image_in_the_registry_is_not_a_deploy_the_vm_can_keep_running_the_old_tag, read_the_sha_the_site_is_serving_not_local_head_version_is_the_control_engineeri]
---

## Claim
Confirm a capability from the running system, in three separate steps: the change is in the branch, the running process reports a build that contains it, and the runtime configuration the feature needs is present. Each step has its own failure mode, and a build badge answers none of them.

## Why
These are three different systems: version control, a deployment pipeline, and runtime state. A registry can hold a new image that no host is running; a run can be marked cancelled on a trailing step after its deployment succeeded; and correct, serving code can still do nothing because a credential or setting it depends on is absent. Each check is valid at its own level and silent about the next.

## Apply when
- Declaring a feature available to users
- A change is confirmed merged and deployed, and still does not work
- A build badge disagrees with what the service reports
- A feature needs a credential, mount, or setting that ships separately

## Evidence
Measured: a feature was merged and confirmed serving by build identity, and still could not work, because the runtime configuration it required held zero credentials of the needed kind. Separately a run read as cancelled in the build API while the service it deployed was already serving that build - it had been cancelled on a trailing self-scan step after the deployment succeeded. And a successfully pushed image was confirmed in the registry while the host kept running the previous tag.
