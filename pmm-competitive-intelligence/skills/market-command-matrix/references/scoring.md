# Scoring

Reference for `market-command-matrix`. Read it in Steps 4 to 6. Contents: 1 Mindshare, 2 Resource Strength, 3 Cut-offs and flags, 4 Tiers, 5 Overrides, 6 Chart coordinates.

The source article does not disclose how mindshare is calculated and gives no numeric cut-offs. It says mindshare leans mainly on the unaided question, that site-visit data can be added, and that scores can be overridden. Everything numeric below is a house default, shown on every run and editable.

## 1. Mindshare (0 to 100)

For each competitor, three shares from the survey, each as a percentage of all respondents:

- **Unaided:** named first in Question 1. Name matching: merge spellings and product names for one company; count a parent company and its product once.
- **Familiar:** selected in Question 2.
- **Using:** selected in Question 3.

| Inputs | Weights |
|---|---|
| Survey only (default) | Unaided 50, familiar 25, using 25 |
| Survey plus site-visit share (optional, your own traffic estimate for each competitor's site, named source and date) | Unaided 40, familiar 20, using 20, visits 20 |

`mindshare = sum(weight × share)`. Unaided carries the most because it is recall with no prompt. State the weights in the record. If the user changes them, record the change and the reason, and say that earlier matrices used other weights so a comparison is approximate.

Your own product is the reference point: show its score, do not plot or tier it.

## 2. Resource Strength (1 to 5)

Scored by you, judged only by what the competitor dedicates to your specific market, not their size overall. A giant with a side product in your market is not a 5.

| Score | Reads as |
|---|---|
| 5 | A market leader: a dedicated team and sustained investment in this market |
| 4 | Clearly invested: growing team or steady releases aimed at this market |
| 3 | Mixed focus: present in the market but it is one of several priorities |
| 2 | Stretched or fading: small team, thin releases, attention elsewhere |
| 1 | Negligible dedication: a general tool used incidentally, or a very young company |

The source gives the endpoints (a market leader scores 5; a general spreadsheet tool or a six-month-old startup scores 1). The middle rows are this skill's wording.

Evidence for a proposed score, each with a source name and a date from this run: team and careers pages (roles aimed at your category), funding announcements, release notes in the category, partner and ecosystem pages. Tag a score with its sources, or `[A]` when it is your judgment alone. A score is never taken from memory, and a stat read from a page is quoted with that page's date.

## 3. Cut-offs and flags

- **Mindshare is high** when the score is above the median score of the surveyed competitors. With few competitors the median is coarse; say so.
- **Resources is high** when the score is 4 or 5.
- **Flag as near a cut-off** a competitor within 5 mindshare points of the median, or with resources of 3 (one point from high).
- A cut-off set by the user replaces the default and is recorded with its reason.

## 4. Tiers

The names and quadrants follow the source. The "Effort it earns" column is this skill's default and the hook for other skills.

| Tier | Mindshare | Resources | Source's posture | Effort it earns | Plays unlocked |
|---|---|---|---|---|---|
| All Out Attack | High | High | Focus here: the full offense | Candidate for a `competitive-profile` roster seat; swept on the sweep schedule; a plan from the plays at right | #1 to #4 and #5 to #13 |
| Harvest | High | Low | Generic solutions people use: create doubt, make switching easy | A real plan, not a light touch: the foundational plays plus the switching plays. Sweep on the sweep schedule | #1 to #4 and #5 to #10 |
| Monitor | Low | High | Watch until they move into All Out Attack | No plays and no card. Sweep for funding, hiring and launches in your market. Promote on a move | none |
| Ignore | Low | Low | Do not spend time; alerts flag changes | None. Re-check at the next matrix | none |

### Plays by number

The numbers follow the source's Part 3 playbooks. Paraphrased: say "per the source" when relying on them, and do not quote.

| # | Play | Tiers |
|---|---|---|
| 1 | Comparison page per competitor | All Out Attack, Harvest |
| 2 | Organic and paid search on competitor and "alternative" terms | All Out Attack, Harvest |
| 3 | Competitor customer lists: switch-focused outreach and ads | All Out Attack, Harvest |
| 4 | Battlecards for sales (needs this matrix as an input) | All Out Attack, Harvest |
| 5 | Win-win partnership | All Out Attack (modified), Harvest |
| 6 | Mini-product that funnels users to yours | All Out Attack (modified), Harvest |
| 7 | Integration with competitor-specific onboarding | All Out Attack (modified), Harvest |
| 8 | Migration services or software | All Out Attack (expanded), Harvest |
| 9 | Ad campaigns that expose weaknesses, only if claims are provable | All Out Attack (more aggressive), Harvest |
| 10 | Contract buyouts | All Out Attack (more aggressive), Harvest (less resistance expected) |
| 11 | Guarantees for switchers | All Out Attack |
| 12 | Sales incentives for competitive wins | All Out Attack |
| 13 | Wedge strategy: one customer-valued, hard-to-copy attribute, held for years | All Out Attack |

Low-mindshare competitors (Monitor, Ignore) get none of these: the source advises against playbooks aimed at them because it amplifies them. Its defensive posture is "above the fray": no public response, keep tracking, private good-faith outreach to keep a paper trail, and a public reply only if the attacks escalate. This skill lists plays; it never runs them. Inputs the plays need (the Attack Vector Grid, a Judgment Log) are not built by this skill: name them as missing when relevant.

If more than five competitors are All Out Attack, rank them (mindshare, then resources) and say that `competitive-profile` holds five seats. This skill never writes the roster.

## 5. Overrides

A manual tier change is allowed and always carries:

```yaml
competitor: [name]
survey_tier: [tier]
override_tier: [tier]
reason: [one sentence: the specific observation]
source: [named source, or "user judgment"]
expires: [YYYY-MM-DD, 180 days at most from today]
```

An override changes the tier, never the scores. When it expires, the tier returns to the survey result unless the user renews it with a new reason. Show the survey tier and the override together everywhere.

## 6. Chart coordinates

The chart is a quadrant plot: mindshare across, resources up, as in the source. Mermaid's `quadrantChart` splits at 0.5, so scale each axis so the cut-off lands on 0.5. Round to two places.

- **x (mindshare):** with `med` the median and `top` the highest score: at or below `med`, `x = 0.5 × score / med`; above it, `x = 0.5 + 0.5 × (score − med) / (1.1 × top − med)`.
- **y (resources):** `y = (resources − 0.5) / 6`. A 3 gives 0.42, a 4 gives 0.58, so the line at 0.5 separates 3 from 4.
- A competitor exactly on the median is at x = 0.5 and sits on the line: say so in its label as "[Name] on median".
- Point labels use letters, digits and spaces only. Parentheses, colons, commas and brackets break the chart: the Mermaid parser rejects "Name (on median)". Rewrite such a name in plain words.
- Quadrant names: top right All out attack, top left Monitor, bottom right Harvest, bottom left Ignore.

