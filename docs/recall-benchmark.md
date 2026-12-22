# Recall benchmark

The brain is only useful if the right entry comes back when an agent is thinking in its own
words, not in the entry's words. Replaying each entry's own `Apply when` triggers as queries
scores almost perfectly and proves nothing - it is a verbatim lookup. This benchmark uses
natural task phrasing instead.

Run it inside a Prime Agent session, against the installed global state:

```python
rlm.harness.search("<query>", limit=5, global_=True)
```

Prime ranks by weighted term overlap over an entry's title, content, path and id, discounted
by how many entries contain the term. Rare, distinctive words therefore decide the ranking,
and a query made only of common words ("should I report this as done") cannot be fixed by
rewording the entry - every candidate contains those words.

## Result, measured 2026-11-19 on 130 installed entries

Rank of the expected entry in the top 5. `-` means it was not in the top 5. "Before" is the
wording as it stood at `5f0b269`; "after" is with widened `Apply when` triggers.

| Query | Expected entry | Before | After |
|---|---|---|---|
| `should I spawn subagents for this work` | `(no single expected entry)` | - | - |
| `how do I run the database tests` | `run_the_control_plane_suite_in_network` | 3 | 3 |
| `the user says the website does not load` | `check_the_ingress_from_the_server` | 5 | 5 |
| `can I add a retry here` | `retries_on_writes_need_idempotency` | 1 | 1 |
| `my test passed first try` | `prove_a_test_fails_when_the_defect_is_present` | - | 1 |
| `the container cannot write to the shared folder` | `a_named_volume_root_is_owned_by_root` | 1 | 1 |
| `is it safe to delete this unused function` | `grep_cannot_prove_code_is_dead` | 1 | 1 |
| `where should I put this new service's port` | `threat_machina_host_services_2026_11` | 1 | 1 |
| `the healthcheck is green after deploy` | `lazily_applied_migrations_make_healthy_meaningless` | 1 | 1 |
| `I want to send the user this surprising result` | `send_the_finding_with_its_control` | 1 | 1 |
| `how do I give the agent a file` | `aoe_attachments_do_not_reach_prime_agent` | 2 | 1 |
| `proxy the app under /app` | `a_root_absolute_bundle_cannot_live_under_a_path` | 1 | 1 |
| `the suite is green but it skipped a lot` | `a_fake_store_validates_what_the_real_one_does_not` | 1 | 1 |
| `my scheduled job keeps repeating itself` | `a_stored_instruction_is_a_snapshot` | 1 | 1 |
| `I need to store a token somewhere` | `never_write_a_secret_where_it_can_be_read` | 5 | 5 |
| `hand this task to another agent` | `(no single expected entry)` | - | - |
| `nothing came back from the query` | `an_empty_result_may_be_the_wrong_population` | - | 1 |
| `should I report this as done` | `name_the_rung_your_evidence_reaches` | - | - |

Top-3 hit rate: **11/16 before, 13/16 after**. The three that still miss are
queries whose every term is common across the corpus. That is a property of the ranker, not of
the entries, and the fix for it is not more synonyms - it is that standing rules belong in the
context file, which is read whole, rather than in the ranked digest.

## What changed

Seven entries gained trigger wording an agent would actually use: "subagent" beside
"delegation", "a test passes on the first run", "store a token, key or password", "a query,
search, list call or grep came back with nothing", "report work as done", "the site, page or
dashboard does not load".
