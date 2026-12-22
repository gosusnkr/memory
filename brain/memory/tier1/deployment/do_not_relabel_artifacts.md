---
id: do_not_relabel_artifacts
title: "Retagging an existing artefact under a new build's tag manufactures false provenance"
kind: memory
tier: 1
topic: deployment
status: active
measured_on: 2026-10-06
tags: [artifacts, provenance, containers, supply-chain]
supersedes: []
source_ids: [retagging_an_unbuilt_image_manufactures_false_provenance, compare_build_id_not_git_sha_across_multi_repo_planes, single_image_tag_pin_forces_retag_and_manufactures_false_build_provenance]
---

## Claim
Pin deployments to immutable digests and never relabel an older artefact so a tag resolves. If a pipeline skips rebuilding part of a system, let the manifest reference the previous digest explicitly instead of copying it under the new build's name. Across components from different repositories, compare the build identity baked into each artefact, not source revisions.

## Why
A tag is metadata, not content. Once an old artefact wears a new build's tag, every later audit reads it as having been built by that run, and the error is unrecoverable from the registry alone. Cross-repository source comparisons are meaningless for the same reason - the components have no common revision - so the build identity recorded inside each artefact is the only honest key.

## Apply when
- A pipeline has a fast path that skips rebuilding some artefacts
- Deployment manifests pin every component to one shared tag variable
- Auditing what is actually running across several components
- Investigating a defect that should have been fixed in this build

## Evidence
Measured: a deployment manifest pinned every service to one tag variable, so a skip path had to retag the previous image into the current build's tag; an image labelled with one build number contained an earlier one. The same estate standardised on the build identity recorded inside each image as the cross-component key, because the components came from three different repositories.
