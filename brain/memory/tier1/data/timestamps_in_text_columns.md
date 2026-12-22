---
id: timestamps_in_text_columns
title: "Two valid renderings of the same instant are not comparable as text"
kind: memory
tier: 1
topic: data
status: active
measured_on: 2026-10-02
tags: [time, sql, comparison, interoperability]
supersedes: []
source_ids: [cross_service_timestamp_compares_two_utc_iso_8601_renderings_are_not_string_comp, mixed_iso_timestamp_formats_in_text_columns_the_error_is_sub_second_sqlite_datet]
---

## Claim
If services write timestamps into text columns, order and comparison depend on the exact rendering each writer uses. Store a single canonical format (or a real timestamp type), and never compare strings written by different producers. The error band is small, which makes it worse.

## Why
String comparison is lexicographic over whatever each writer emitted: with or without fractional seconds, with a trailing zone letter or an offset, with a space or a separator between date and time. Rows that differ by less than one second then sort wrongly, and comparisons against the database's own current-time function fail on the separator alone. Because most comparisons are far apart in time, the defect appears only under load or at boundaries, and looks like flakiness.

## Apply when
- Two services write timestamps into the same table
- Ordering, max, or window queries over a text timestamp column
- Comparing a stored timestamp with the database's current-time function
- A defect appears only for events close together in time

## Evidence
Measured: one service wrote second-precision timestamps with a trailing zone letter while another wrote microsecond precision, so ordering was wrong only for rows inside the same second. Separately a guard compared an application-written timestamp against the database's own current-time rendering, which uses a space where the application used a separator, so the comparison failed on a single character.
