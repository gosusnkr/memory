---
id: substring_assertions_over_whole_documents
title: "Never prove presence by searching a whole document; scope absence checks to the region that carries the property"
kind: memory
tier: 1
topic: testing
status: active
measured_on: 2026-10-09
tags: [testing, assertions, regression, documentation]
supersedes: []
source_ids: [negative_substring_assertions_punish_documentation_assert_on_structure_property_, assert_on_structure_or_a_named_line_never_on_a_substring_of_a_whole_rendered_doc, never_prove_presence_by_searching_a_whole_document_proving_absence_that_way_is_f, whole_document_negative_substring_assertions_decay, grep_anti_regression_test_must_strip_comments, source_text_assertion_can_match_the_comment_quoting_the_old_sentence]
---

## Claim
Do not assert that a rendered document, serialised payload, or source file contains a string; assert on structure - a property name, a located line, a log record, a parsed field. Whole-document absence checks are legitimate but must be scoped to the region that carries the property, or they fire on prose, comments, and unrelated new content.

## Why
A document contains text written for many reasons. A presence check passes as soon as any part of the document - a description, a comment, a new unrelated section - happens to contain the token, so it fails silently into a false pass that gets banked as progress. An absence check over the same document fails loudly on innocent text, so it punishes writing documentation and gets deleted. The two directions fail in opposite ways, which is why the polarity decides the instrument.

## Apply when
- Writing a test that greps rendered output, a spec file, or source text
- Adding an anti-regression guard that forbids a removed constant or old wording
- A test fails after a documentation, comment, or copy change with no behaviour change
- Reviewing an assertion built on `json.dumps(...)` or a full page body

## Evidence
Measured across two repositories in one afternoon: an OpenAPI guard asserted a field name was absent from `json.dumps(spec)` and fired on the route description promising that the field never appears - the documentation broke the test that enforced it. A report test asserted a phrase was present in a whole markdown document and turned green when an unrelated new section printed the same phrase for a different reason. An anti-regression test that grepped a file for a removed duration constant failed on the author's own comment explaining the removal. An ordering test built on `src.index(...)` compared the position of a quoted sentence inside a comment, not the code.

## Anti-pattern
Treating "the string is in the output" as equivalent to "the behaviour is correct".
