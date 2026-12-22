---
id: grep_cannot_prove_code_is_dead
title: "A word boundary does not exist inside an identifier: a text search cannot prove code is dead"
kind: memory
tier: 1
topic: review
status: active
measured_on: 2026-10-08
tags: [dead-code, search, auditing, refactoring]
supersedes: []
source_ids: [a_word_boundary_does_not_exist_inside_an_identifier_grep_w_cannot_prove_a_functi, four_rungs_reachable_present_imported_executed_a_module_with_green_tests_and_no_]
---

## Claim
Deleting code because a search found no callers is unsafe: identifiers appear inside longer identifiers, in attribute access, in dynamic dispatch, in configuration, and in other languages in the same repository. Answer reachability with a call graph, an import census, or an executed-coverage run, and state which of those you used.

## Why
Text search answers "does this sequence of characters appear", which is neither necessary nor sufficient for "is this function called". Word-boundary options make it worse by excluding genuine matches inside compound identifiers. The result is a confident negative, which is the direction that leads to deletion.

## Apply when
- Proposing to delete a function, module, or endpoint
- Auditing whether a feature is used
- Reporting that something has zero call sites
- A search finds nothing and you are about to conclude absence

## Evidence
Measured: a published claim that a function was dead - with a wiring analysis correct in every detail - was retracted five minutes later, because the search used a word-boundary match and the real call site referenced the name inside a longer identifier. The same estate adopted an explicit ladder of reachability claims after three separate checks each passed over genuinely dead code.
