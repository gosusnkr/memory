# Curation

The value of a brain is not what it contains. It is what it refuses to contain.

A store of 990 remembered things is not a brain, it is a log. Nine hundred of those entries
were true for one afternoon. The curator's job is to find the thirty that are still true next
year, write them once, and delete the rest.

## What earns an entry

An entry earns its file if all four hold:

1. **It was observed, not assumed.** Something measurable happened: a check passed that should
   have failed, a retry duplicated a record, a readiness probe lied. "Be careful with X" is not
   an entry.
2. **It will still be true in a year.** Build numbers, ticket states, who is on holiday, which
   branch is current - these expire. Drop them.
3. **It changes what an agent does.** If recalling it would not alter a decision, it is trivia.
4. **It is not already written down.** Check for a near-duplicate first. Extending the brain is
   cheap; keeping it coherent is not.

## What does not

- Session status, current blockers, in-flight work.
- One-off numbers with no rule attached.
- Restatements of general knowledge the model already has.
- Three lessons bundled into one entry. Split them.
- Anything that cannot be said without naming a credential.

## Writing an entry

### One claim per entry
The `## Claim` section is the entry. Everything else supports it. If you cannot state the claim
in three sentences, you have more than one claim.

### The mechanism is mandatory
`## Why` must say why the claim is true. An agent that knows only the rule applies it in the
wrong place; an agent that knows the mechanism recognises the new case. If you cannot write the
mechanism, you have not understood the thing yet - do not write the entry.

### Triggers, not theory
`## Apply when` is the retrieval surface. Write the situations in the words an agent would be
thinking in at that moment: "a test passes on the first run", "a retry is about to be added to
a write path".

### Evidence, de-identified
`## Evidence` states what was observed and when. For tier 0 and tier 1, strip the identifiers:

> Bad: "build 251905 in Infosec.Lab failed with degraded=true"
> Good: "measured 2026-10-27: a CI gate reported a pass while one of six analysers had not run"

The lesson survives; the estate stays private. CI enforces this with `schema/deny-terms.txt`.

### Prose
Short sentences. Concrete verbs. No invented vocabulary - do not coin a term when plain words
work, and never imply a label is standard when you just made it up. No marketing tone. The
reader is an agent under time pressure, or an engineer deciding whether to trust this file.

## Superseding, never appending

When an entry turns out to be wrong or incomplete:

1. Write the corrected entry as a NEW file with a new id.
2. List the old id in `supersedes`.
3. Set the old entry's `status: superseded`. Do not delete it - the history of a wrong belief is
   useful, and CI checks that the pair is consistent.

Never fix an entry by adding a paragraph that contradicts the one above it. An entry that argues
with itself transfers the confusion straight into the agent.

## Tiers, decided by one question

> Would this still make sense to someone who has never heard of this organisation?

- Yes, and it is about how an agent works -> **tier 0**
- Yes, and it is about engineering craft -> **tier 1**
- No -> **tier 2**

When in doubt, tier 2. It is better to under-export than to ship a "universal lesson" that only
makes sense inside one pipeline.

## Review

Every change arrives by pull request. The reviewer asks four questions:

1. Is the evidence real, and is the date there?
2. Does anything already in the brain say this?
3. Will this be true in a year?
4. For tier 0 and 1: would an outsider understand it with no context?

CI runs `brainctl validate` on every push: schema, required sections, duplicate claims,
credential-shaped strings, and the tier 0/1 term denylist.

## Pruning

Pruning is not maintenance, it is the main activity. Once a quarter:

```bash
python -m brainctl stats
```

Read every entry in the largest topic. For each one ask: did this change a decision in the last
three months? If not, it is a candidate for deletion. A brain that only grows will eventually be
ignored, which is the same as not existing, but more expensive.
