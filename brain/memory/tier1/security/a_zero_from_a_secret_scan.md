---
id: a_zero_from_a_secret_scan
title: "A zero from a secret scan bounds what you imagined, not what is there"
kind: memory
tier: 1
topic: security
status: active
measured_on: 2026-10-09
tags: [secrets, detection, auditing, false-negatives]
supersedes: []
source_ids: [a_zero_from_a_secret_scan_is_the_most_dangerous_number_on_a_board_and_printing_y, a_shape_based_secret_sweep_bounds_what_you_imagined_not_what_is_there_an_under_c, a_shape_based_sweep_bounds_what_you_imagined_a_value_based_sweep_bounds_what_you, grep_for_eyj_is_not_a_credential_test_decode_exp, a_token_shaped_string_is_not_an_exposed_credential_decode_the_payload_before_you]
---

## Claim
Report what a credential sweep covered, not just its result: which shapes were searched, which paths, and over what history. Shape-based searches miss any secret whose format you did not anticipate, and value-based searches only cover the secrets you hold. A token-shaped string is not automatically an exposed credential - decode or check validity before calling it a leak, and report presence and exposure as separate counts.

## Why
A zero is an under-count wearing the clothes of an all-clear: it has the same form as a real negative result, and printing the patterns next to it adds the appearance of rigour without widening the search. The reader then stops looking. The error is asymmetric - a false alarm costs an investigation, a false zero closes the subject.

## Apply when
- Publishing the result of a credential or secret sweep
- Reporting that a repository or directory is clean
- Someone reports a token-shaped string as a leak
- Choosing between pattern-based and value-based searching

## Evidence
Measured against the author's own work: a sweep over seven secret shapes across history published "one distinct live credential in history, zero at the current revision"; a parallel sweep found three credentials across five files, including formats that matched none of the patterns. In the same estate three people independently reported a token-shaped string as an exposure; decoding every such token showed all 22 files held expired samples, the newest 65 days old. A different scan published per-file counts with its patterns printed beside them while a live token sat in all three files.

## Anti-pattern
Publishing a zero without stating the search space it was taken over.
