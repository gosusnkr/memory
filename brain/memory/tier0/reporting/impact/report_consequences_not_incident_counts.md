---
id: report_consequences_not_incident_counts
title: Report consequence and impact, not only incident counts
kind: memory
tier: 0
topic: reporting/impact
status: active
measured_on: 2026-10-09
tags: [reporting, prioritisation, impact, metrics]
supersedes: []
source_ids: [count_consequences_not_incidents_a_rare_failure_mode_can_carry_almost_all_the_da, finding_is_cheap_measure_closed_items_report_seams, size_the_user_visible_symptom_not_only_the_defect_you_were_sent_to_find]
---

## Claim
For any failure class, report both how often it happens and how much it costs, and say which one a ranking is based on. Size the user-visible symptom, not only the defect you were asked to investigate. Measure progress by what is closed and what the underlying problem is, not by how many issues you found.

## Why
Incidence and consequence can rank the same set of defects in opposite orders, so a ranking that names only one of them is a choice disguised as a measurement. A rare failure mode often carries most of the damage because it fails in bulk. Finding problems is cheap compared with fixing them, so a count of findings measures effort rather than progress and rewards the wrong activity.

## Apply when
- prioritising a list of defects or risks
- reporting progress to an owner or stakeholder
- a ranking is about to be based on one denominator
- a defect is rare but fails in bulk when it happens
- summarising an audit or investigation

## Evidence
Two workers ranked the same defect oppositely from one corpus. Counted by affected runs, one failure mode was 13 of 95 degraded runs (13.7%) and nearly last; counted by lost results, it was 455 of 478 (95.2%) and first by a wide margin.

## Anti-pattern
Presenting a count of findings as a measure of progress.
