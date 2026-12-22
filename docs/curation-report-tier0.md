# Tier 0 curation report

*A record of the curation pass of 2026-10-27. Every count below describes that pass and is
frozen; entries have been added since. Run `brainctl stats` for what is in the brain today.*

**Source:** 994 entries read from the dump (all of them, by title; ~700 by content excerpt for the clusters that produced files).
**Emitted:** 47 tier-0 files in this directory, one claim per file.
**Distinct source entries cited:** 224 in `source_ids` across the 47 files.

## Method
1. Loaded all 994 rows and read every title. A first pass with TF-IDF + k-means (40 clusters) was abandoned: the clusters keyed on estate vocabulary (scanner names, repository names, ticket numbers) rather than on the lesson, so the clustering was redone by hand over the titles.
2. Filtered out titles that only make sense inside one estate (named scanners, named repositories, pipeline ids, console routes, personal names). That left ~690 tier-0 candidates.
3. Grouped the candidates into ~50 themes by title pattern, printed the size of each theme, then read content excerpts from representative members of each theme to ground `## Why` and `## Evidence` in what was actually observed rather than in the title's wording.
4. Wrote one file per distinct claim, merging every duplicate into it and listing all contributing ids in `source_ids`.
5. Re-read all output files and pruned (see "Merged on review").

## Shape of the emitted set
- evidence, instruments and measurement: 18 files
- verification: 8 files
- diagnosis: 7 files
- delegation and coordination: 5 files
- reporting and honesty: 4 files
- tooling hygiene: 4 files
- asking a human: 1 file

## Merge decisions
- The timestamp cluster (16 sources) collapsed into two claims that have different mechanisms: emit values instead of typing them, and always write the full date. The large source population was drift anecdotes restating one rule.
- Scope metadata (reader, host, directory, revision, filters) and "a bare number is not comparable" merged into one entry; the separate "unknown is a claim" sources became their own entry about negative results, because the mechanism is about closing a question rather than about comparability.
- "Instrument pointed at the wrong population" and "a zero from an unvalidated detector" were written as two files, then merged on review: both are answered by the same action, running the instrument against a known-positive case.
- "Never truncate a long run" merged into "publish the tally the tool printed" — same claim, different instrument.
- "A relay drops the hedge" merged into "send the finding with its control".
- "A vivid false line travels further than a dull true one" merged into the retraction entry.
- Small-sample claims and "repeat runs over identical input are not independent" merged into one entry about run counts.
- Several near-identical sources on census-after-one-instance, caller enumeration and signature attribution merged into one entry, because the distinct action in all of them is enumerate the class before closing.

## Deliberately dropped
- **Estate-specific lessons (the large majority).** Anything that only holds inside one CI, scanner, console, repository layout, ticketing system or deployment pipeline. These are tier 1 or tier 2 material.
- **Harness-specific mechanics.** Message size limits, specific subagent APIs, REPL-only behaviours: true but not portable across agents.
- **Session status and one-off numbers.** Progress notes, "N tests currently red", branch names, ticket outcomes. They expire.
- **Rules with no mechanism.** Entries whose content restated an instruction without saying why it is true. Where the source population had no mechanism anywhere, no file was emitted.
- **Obvious statements.** "Read the error message", "do not guess" and similar were dropped unless a source carried a non-obvious mechanism, in which case the mechanism is what the file is about.
- **Duplicates of an emitted claim with nothing added.** Listed in `source_ids` of the surviving file instead.

## De-identification
Company, product, repository, host, person and ticket names were removed from all claims, mechanisms and evidence. Evidence is phrased as "measured while auditing a shared report directory", "a multi-agent session", "a single-worker service". Dates and measured numbers were kept because they are the evidence. Generic tool categories are named only where the lesson is about that tool class (shell quoting, process environment, exit codes).

**One residual:** three ids in `source_ids` contain an estate word inside the original entry id. They are provenance pointers back into the dump, not content, and were kept so the merges stay traceable. Strip them if `source_ids` is ever published outside this estate.

## Uncertain
- Two entries rest on a single observed incident each (`one_cause_found_does_not_mean_one_cause_exists`, `declare_self_referential_verification`). The mechanism generalises, but the evidence is one case.
- `ask_when_the_answer_is_cheap_to_get` and `never_write_a_secret_where_it_can_be_read` encode standing operating rules rather than a measured incident; `measured_on` reflects when the rule was in force, not an experiment.
