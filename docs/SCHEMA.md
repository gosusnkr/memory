# Schema

One entry is one markdown file with YAML front matter. The file is canonical; everything else
is rendered from it.

Path convention (not enforced by code, but used by both adapters' grouping and by humans):

```
brain/<kind>/tier<tier>/<topic>/<id>.md
```

## Front matter

| Field | Required | Type | Meaning |
|---|---|---|---|
| `id` | yes | string | Stable identifier, snake_case. **Must equal the filename stem.** Never reuse an id. |
| `title` | yes | string | One line stating the claim. Shown in indexes and harness digests. |
| `kind` | yes | `memory` \| `prompt` \| `skill` | `memory` is a lesson; `prompt` is a standing behavioural rule; `skill` is a documented procedure. |
| `tier` | yes | `0` \| `1` \| `2` | 0 universal agent lesson, 1 engineering practice, 2 estate-specific. |
| `topic` | yes | string | Slash path, e.g. `evidence`, `testing/contracts`. Used for grouping. |
| `status` | no | `active` \| `superseded` | Defaults to `active`. Only `active` entries are exported. |
| `measured_on` | no | `YYYY-MM-DD` | When the evidence was observed. Omit only for entries that are not evidence-backed. |
| `tags` | no | list of strings | Two to five lowercase tags. |
| `supersedes` | no | list of ids | Entries this one replaces. Each must be `status: superseded`. |
| `source_ids` | no | list of strings | Provenance: the raw harness entry ids this was distilled from. |

## Body

Four required level-2 sections, in this order, each non-empty:

| Section | Contains |
|---|---|
| `## Claim` | The rule, in two to four sentences, stated so an agent can act on it. Must not merely restate the title. |
| `## Why` | The mechanism. Why the claim is true. |
| `## Apply when` | Three to six bullet triggers, in the words an agent would be thinking at that moment. |
| `## Evidence` | What was observed, and when. De-identified for tiers 0 and 1. |

One optional section:

| Section | Contains |
|---|---|
| `## Anti-pattern` | The weaker behaviour this entry exists to prevent. |

## Validation rules

`brainctl validate` fails on:

- missing or malformed front matter, a missing required field, or a key that is not in the
  table above
- `id` that does not match the filename, or a duplicate `id`
- an invalid `kind`, `tier` or `status`
- an `id`, `topic` or `measured_on` whose value is the wrong shape, or a tag that is not a
  lowercase word - including `tags: [api, null]`, which YAML reads as a `None`
- any missing or empty required section
- a `## Claim` that only restates the title
- two entries whose claims are identical after whitespace normalisation
- a credential-shaped string anywhere in the body - private key blocks, bearer tokens,
  52-character hex tokens, `password: ...` style assignments, long base64 blobs
- a tier 0 or tier 1 entry containing a term from `schema/deny-terms.txt`
- an entry that `supersedes` another which is still `status: active`

`brainctl/validate.py` is the whole contract. There is deliberately no second machine-readable
schema beside it: this repository carried an `entry.schema.json` that nothing imported, and
because nothing ran it, it drifted until it rejected the entries it claimed to describe. One
validator that runs on every push beats two that can disagree.
