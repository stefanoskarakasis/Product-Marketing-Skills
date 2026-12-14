# Matrix record format

Reference for `market-command-matrix`. Read it in Step 9 (Save and Propose Brain Note). Other skills read the records; this is the format they rely on.

## 1. Record

Saved as `/context/market-matrix/YYYY-MM-DD-HHMM.md`. Never overwrite; the newest by date and then time is current.

```markdown
---
category: [market in the buyer's words]
status: final            # final | held | shifts (shifts: changes only, plus `build_record:` pointing to the newest build)
built: [YYYY-MM-DD]
previous: [previous file name or "none"]
survey_n: [n]
survey_n_by_source: [own database n, panel n, other n]
sample_floor: [number]
survey_dates: [YYYY-MM-DD to YYYY-MM-DD]
weights: [unaided/familiar/using(/visits)]
mindshare_cutoff: [median score]
resources_cutoff: 4
brain: [confirmed | declined | none proposed]
---

# Market Command Matrix: [category]

## Tiers
| Competitor | Mindshare | Resources | Evidence | Tier | Survey tier | Plays | Flag |
| [name] | [0-100] | [1-5] | [sources or [A]] | [tier] | [tier] | [numbers, or none] | [near cut-off] |

## Chart
```mermaid
quadrantChart
    title Market Command Matrix: [category]
    x-axis Lower mindshare --> Higher mindshare
    y-axis Lower resources --> Higher resources
    quadrant-1 All out attack
    quadrant-2 Monitor
    quadrant-3 Ignore
    quadrant-4 Harvest
    [name]: [x, y]
```
Coordinates per `references/scoring.md` section 6.

## Your product
Mindshare [score] (reference only, not tiered).

## Changes since [previous date]
- [competitor]: [old tier] to [new tier]. Hypothesis: [text]. (or "unexplained, re-check")

## Overrides active
- [override block, as in scoring.md]

## Context columns
| Competitor | Recommend (mean, n) | Most valued | Least valued |

## Held
- [what blocked a tier and what unblocks it]

## Evidence log
- [source, retrieved date, what it supports]
```

A `held` record has the front matter, the Held section and the evidence log only: no tiers and no chart.

## 2. Section 3 note

At most six lines, each with its date. Shown as exact text and appended only on a yes.

```markdown
### Market Command Tiers (as of [YYYY-MM-DD], n=[n])
- All Out Attack: [names]
- Monitor: [names]
- Harvest: [names]
- Ignore: [names]
- Overrides: [name: survey tier to override tier, expires date] (or "none")
- Source: `/context/market-matrix/[file name]`
```

## 3. Who reads the record

| Skill | Reads | For |
|---|---|---|
| `competitive-profile` (roster mode) | Tier and rank of All Out Attack competitors | Proposing who takes the five seats |
| `media-monitoring` | Tier | How deep to sweep each competitor |
| `competitive-battlecard` | Tier | Showing it beside the roster position |
| A playbook-picking skill (future) | Tier and the Plays column | Choosing among the plays a tier unlocks |
| `competitive-briefing` | Changes since the last matrix | A "what moved" item |

Each of those reads is optional: with no matrix, they behave as before. They are wired in by their own changes, not by this skill.
