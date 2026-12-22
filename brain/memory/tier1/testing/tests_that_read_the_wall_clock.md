---
id: tests_that_read_the_wall_clock
title: "A test whose operands come from the wall clock is a timed fuse"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-10
tags: [testing, flaky, time, fixtures]
supersedes: []
source_ids: [wall_clock_assertions_are_one_day_fuses, test_operands_from_wall_clock_are_red_by_the_clock, qanas_console_test_red_between_0000_and_0200_utc, qanas_console_midnight_clock_fuse_lost_scans_test, a_pair_that_spans_midnight_differed_by_two_things_re_run_the_single_divergent_te, a_failure_set_delta_of_one_can_be_the_wall_clock_re_run_the_single_test_on_the_p]
---

## Claim
If a test derives either side of a comparison from the current time, it is correct only inside a window. Pin the clock (inject "now", freeze it, or use a fixed fixture), or assert the shape of the output rather than a computed age. When two arms of a comparison run at different wall-clock times, a one-test difference between them may be the clock, not your change.

## Why
Wall-clock operands move between runs, between arms, and between timezones. The assertion then encodes an accidental relationship between the fixture and the day it was written. The failure appears long after the commit, in someone else's run, and looks like a regression or flakiness - so it is diagnosed as an unstable test rather than an unpinned input.

## Apply when
- Writing an assertion about an age, a due date, a retention window, or an expiry
- A test is red only inside a particular hour range or only on some machines
- Comparing two full-suite arms whose failure sets differ by one id
- Reviewing a test that uses the database's own `now()` on one side and the application's clock on the other

## Evidence
Measured three times in one estate. A page test asserted the rendered text "that date passed 22 days ago" against a fixed fixture date: it was true for exactly one day and then red forever, unnoticed because no runner ran it. Another test took its row timestamp from the application clock and its cutoff from the database's own `now()`, whose string rendering differs; for about 2.5 hours of every 24 the comparison started working and the test that documented the defect went red with the behaviour unchanged. A paired-arm run that differed by a single failing id was cleared by re-running that one test on the untouched base at the same instant.

## Anti-pattern
Labelling a clock-dependent failure as flaky and re-running until it passes.
