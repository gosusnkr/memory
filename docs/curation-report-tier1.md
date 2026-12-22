# Tier 1 curation report — durable engineering practice

*A record of the curation pass of 2026-10-27. Every count below describes that pass and is
frozen; entries have been added since. Run `brainctl stats` for what is in the brain today.*

## Counts
- Source entries read: 994 (all lines of `brain_dump.jsonl`; every title read, ~230 full contents read)
- Entries emitted: 66
- Distinct source ids merged into them: 224
- Topics: api-design 12, data 8, deployment 6, diagnosis 6, observability 5, reliability 5, review 7, security 8, testing 9

## Method
1. Loaded all 994 records and grouped them by `path` and by title terms. The dump is dominated by two
   kinds of record: estate-specific findings (`qanas/findings`, `qanas/api`, `qanas/session`, `vibeflow`,
   about 500 records) and agent-behaviour lessons about evidence, retraction, relaying claims and
   hand-typed timestamps (about 150 records). Neither is tier 1.
2. Read every title, then read the full content of roughly 230 candidate records across the clusters that
   did look like portable engineering craft: testing, diagnosis, API and contract design, deployment,
   data modelling, observability, code review and security hygiene.
3. Wrote one file per distinct claim and merged every restatement into it. The dump restates its best
   lessons many times (one claim appears in up to eight near-identical records, sometimes as the same
   sentence re-saved on later days), so merging was the main work.
4. De-identified: no product, company, person, host, repository, pipeline, build id, endpoint path or
   credential name survives in the prose. Identifiers appear only inside `source_ids`, as required for
   traceability. Figures that carry the force of the evidence (byte sizes, counts, durations) were kept
   because they are not identifying.
5. Re-read all emitted files, checked for restatement between them, and tightened one entry whose
   evidence overlapped another's.

## Clusters found, and what happened to them
| Cluster (approx. size) | Decision |
|---|---|
| Testing discipline: vacuous assertions, substring assertions, clock fuses, red-at-base, suite baselines, collected-count prediction (~120) | 9 entries |
| API and contract design: projections, ignored parameters, paging, null vs absent, batch failure, timeouts, payload size (~90) | 12 entries |
| Data modelling and storage: migrations, null overloading, identity hashes, replace semantics, text timestamps, indexes (~45) | 8 entries |
| Security as practice: secrets in argv, secret-scan zeros, history, permission boundaries, auth probing, read/write gate asymmetry (~60) | 8 entries |
| Code review and change hygiene: caller census, duplicate mechanisms, fix order, dead-code proofs, perf effect of correctness fixes (~55) | 7 entries |
| Deployment safety: build ordering, source pinning, serving vs merged, artefact provenance, permissive defaults (~60) | 6 entries |
| Debugging method: exit codes, verifying side effects, instrument-first, observer effect, hangs (~70) | 6 entries |
| Observability: detector inversion, alert validation, log windows, reachability ladder, shipped-but-off (~40) | 5 entries |
| Runtime reliability: single-worker blocking, process models, mounts, synthetic traffic, timeout data loss (~35) | 5 entries |
| Agent epistemics: retraction, confession, relay protocol, corroboration, pronouns, hand-typed timestamps (~150) | Left for tier 0 |
| Estate specifics: endpoint shapes, scan counts, build numbers, credential inventories, session state, vibeflow build logs (~500) | Left for tier 2 or dropped |

## Notable merges
- `prove_a_test_fails_when_the_defect_is_present` merges five records about vacuous truth: tolerant status
  assertions, `or ""` fallbacks under negative assertions, tests that pin the defect, and a swallowed
  database error that returned an empty dict.
- `substring_assertions_over_whole_documents` merges six records that were three different observations of
  one rule (presence vs absence polarity, comments matching the assertion, documentation breaking its own guard).
- `regression_proof_is_three_numbers` and `prove_a_new_test_is_red_at_base` split one large family: how to
  compare two arms, versus how to prove a new test can detect the defect at all.
- `exit_codes_collapse_three_states`, `verify_the_target_moved` and `reachable_is_not_intact` split a family
  that the dump keeps as one: a three-state exit code, a side effect that was never verified in the target,
  and a merge that is reachable but not intact. They have different remedies, so they are separate files.
- The timestamp family was split: the data-modelling half (`timestamps_in_text_columns`) is tier 1; the half
  about humans typing timestamps into prose is agent behaviour and was left for tier 0.

## Deliberately dropped
- All session state, resume points, work-item numbers, baseline counts for one repository, credential
  inventories, estate censuses, and "verified live today" receipts. These expire.
- All product-surface facts: payload key names, which endpoint paginates at what size, which branch a
  shared checkout is parked on, which pipeline definition deploys. Tier 2 material.
- The large agent-behaviour cluster (retraction overtaking copies, confessions buying credit, relay hops
  losing hedges, prose clocks, sign-offs as measurement claims). Durable, but not engineering craft.
- Near-duplicates that added no mechanism beyond an entry already written, including about a dozen
  one-line re-saves of claims already merged.
- Entries whose only content was a corrected number ("the batch was 14, not 20") or a tool version note.

## Known gaps and uncertainty
- Several records sit on the tier 0/tier 1 border: measurement discipline (denominators, controls,
  instruments). I kept the ones whose remedy is a concrete engineering action (`change_one_variable_and_keep_a_control`,
  `measure_your_instrument_before_the_system`, `your_instrument_can_be_the_load`) and left the ones whose
  remedy is how to speak about a claim.
- `write_the_revert_before_the_experiment` has a single source. I kept it because the practice is durable
  and nothing else in the set covers it.
- All evidence comes from one estate over about four weeks, so the mechanisms are better attested than the
  frequencies. No entry quotes a rate as if it generalised.
