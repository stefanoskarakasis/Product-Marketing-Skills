---
name: market-command-matrix
version: 1.0.0
description: >
  Scores each competitor on mindshare × resources, then assigns the tier (All Out Attack, Monitor, Harvest, Ignore) that sets its effort. Trigger on: "tier my competitors", "market command matrix". Not for profiles (competitive-profile).
metadata:
  author: Stefanos Karakasis
  context: brain-dependent
  quality_gate: true
last_updated: 2026-12-14
---

# Market Command Matrix

Most teams give every competitor the same attention, which means the loudest one gets it. This skill scores every competitor in your market on two axes, how often buyers think of them (mindshare) and how much they can invest in your market (resources), and places each in one of four tiers. The tier says how much effort a competitor earns: who is worth a battlecard and a profile seat, who is only watched, who is ignored. It is the market-wide layer above `competitive-profile`, which keeps five competitors current, and `media-monitoring`, which sweeps their pages. It works from survey data you collect; without it, it drafts the survey and stops.

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it unverified or ask.

## Trigger

- **When:** You want to know which competitors deserve effort, you have (or need to collect) buyer survey data, or you want to see whether any competitor changed tier since the last matrix.
- **Not for:** Keeping five competitor profiles current or choosing the roster → `competitive-profile`. Sweeping competitor pages → `media-monitoring`. A one-page card for a live deal → `competitive-battlecard`. Mapping who buyers compare you to → `alternatives-map`. A weekly read on what changed → `signal-monitor`.
- **Example prompts:**
  - "Tier my competitors."
  - "Draft the survey for our market." (mode `survey`)
  - "Here are 120 survey responses, build the market command matrix." (mode `build`)
  - "Did any competitor change tier since last quarter?" (mode `shifts`)
  - "Override Acme to All Out Attack, they are in 40% of our deals." (edge: needs a reason, a source and an expiry)
  - "Tier my competitors" with no survey data (edge: the skill drafts the survey and stops)

## Inputs

- **Args:** A mode and optionally the survey data. Modes: `survey` (draft the survey kit), `build` (score and tier from survey results), `shifts` (compare the two newest matrices), `override` (record a manual tier change). With no mode: `build` if results are pasted, `shifts` if two or more matrices exist, otherwise `survey`.
- **Defaults:** Mindshare weights 50 / 25 / 25 (unaided, familiar, current use), 40 / 20 / 20 / 20 when site-visit share is supplied. "High" mindshare is above the median surveyed competitor; "high" resources is 4 or 5. All shown on every run and editable. They are house defaults, not from the Patticus article, which gives no numbers.
- **Context keys:**
  - `/foundation/brain.md` (optional, sharper with it): Sections 1 (category), 2, 3 (alternatives), 7, 8.
  - `/foundation/me.md` (optional): format and detail only. `/foundation/gaps.md` (append only).
  - `/context/market-matrix/` (earlier matrices), `/context/competitor-profiles/`, `/context/skill-sessions.md`, `/context/meta-patterns.md` (guardrails).
  - Survey results as a pasted table, a CSV, or a file. Resource evidence: pages you name, `~~company data`, `~~CRM` (deal counts, for overrides only), or pasted material.
  - **Brain contract:** Reads: Section 1 (category, glossary), 2 (market), 3 (alternatives), 7 (priorities), 8 (prohibited, approvals). Writes: Section 3 only, as one appended Market Command Tiers block of at most six lines, after you confirm the exact text. Never writes Sections 1, 2, 4, 5, 6, 7, 8.
  - **Needs / if missing:** Survey results for `build`. If missing: run `survey` and stop. There is no proxy scoring from CRM counts or search interest.

## Pre-flight

- **Constraints first:** read Section 8 `prohibited` and `approvals`. If naming or comparing competitors is prohibited, stop and show the entry.
- **Brain absent: Quick-Brain.** Say once: "No PMM brain found, so I'll ask two questions and hold the answers for this session. Run `product-marketing-context` later (a separate plugin) to keep them." Ask: (1) your category in one phrase; (2) the competitors to score, up to fifteen. Label the matrix "Built from Quick-Brain answers".
- **Competitor list:** from Section 3 `alternatives` (direct competitors only; status quo and DIY are not scored). Confirm it in one line. Anything you add is marked `user-added`.
- **Gap capture** (see the gap capture rule in `SKILL-SPEC.md`): if the category is missing or conflicts across sections, ask one question. Skip: continue with a labelled assumption and append a `skipped` block to `/foundation/gaps.md`.

## Steps

### Step 1: Load Context

Read the brain as above, then the two newest records in `/context/market-matrix/` (the newest by date and time is current). Say in one line what was found: "Brain: Sections 1, 3, 7 present. Last matrix: 2026-09-14, 9 competitors, sample floor 40." State the mode.

### Step 2: Draft Survey (survey)

Read `references/survey-kit.md`. Fill the five questions with your category and the competitor list, give the respondent mix, the anonymity rules and a distribution brief (who, how many per group, from what address). Take the market and geography from the user's message, not the brain: if they conflict, use the user's and log the gap. Ask for the sample floor you will hold results to and suggest no number, because the source gives none; record the answer. Draft only: nothing is sent, posted or collected by this skill.

### Step 3: Intake Results (build, shifts with new data)

Accept the results as pasted, a file or a connector pull. Check the unaided question was asked as an open question before any list was shown (a prompted list is aided, and counts as aided). Count n. If no floor is recorded, ask for one once. Below the floor: save a `held` record with no tiers and name `draft-survey` for more responses; stop. Keep aggregates only: no respondent-level rows, names or emails are written anywhere.

### Step 4: Score Mindshare

Apply `references/scoring.md`: per competitor, the share naming them unaided, the share familiar, the share currently using, then the weighted score from 0 to 100. Your own product is the reference point and is not plotted. Likelihood to recommend and most and least valued features are kept as context columns, not scored.

### Step 5: Score Resources

Resource Strength is a 1 to 5 score you own, judged only by what the competitor dedicates to your specific market. Propose a score for each from sources you name this run (team pages, hiring in the category, funding, release cadence in the category), each with a date; you confirm or change it. A score with no named, dated source is not scored: the competitor is `Held` with the source asked for. Size, funding headlines and "they have loads of money" are not evidence of what is dedicated to your market. Never take a figure from memory.

### Step 6: Place and Tier

Compute the cut-offs (`references/scoring.md`), place each competitor, assign the tier, and flag any competitor within five mindshare points of the median or one resource point from "high". Show the weights and cut-offs. Apply open overrides; an expired one is dropped and named. For each competitor, name the plays its tier unlocks (`references/scoring.md` section 4): Harvest earns a real plan, Monitor and Ignore earn none. Then compute the chart coordinates (section 6).

### Step 7: Compare with the Last Matrix

If a prior matrix exists, list every tier change with a stated hypothesis for each (what moved: survey, resources, an override expiring). A change with no hypothesis is shown as "unexplained, re-check". With no prior matrix, say "first matrix". In `shifts` mode show only the changes, the overrides dropped and what is held, not the full table, and save a short record that points to the newest `build` record instead of copying its scores.

### Step 8: Gate Your Own Matrix

Run the Quality Gate. Fix what the evidence allows; cut what cannot pass. Show the score and failed rows only.

### Step 9: Save and Propose Brain Note

Save to `/context/market-matrix/YYYY-MM-DD-HHMM.md` in the format in `references/matrix-format.md` (never overwrite). If files cannot be written, show the file and say it was not saved. Propose at most six lines for Section 3, show the exact text, and ask: "Add this to Section 3? Existing content stays unchanged." On yes, append; never edit existing text. Record the outcome in the saved matrix.

### Step 10: Hand Off

Say which plays each tier unlocks and which inputs they still need (a Judgment Log, an Attack Vector Grid) when those do not exist. Offer, never perform: `competitive-profile` (roster mode) to give All Out Attack competitors the five seats, `build-battlecard` for the top one, `media-monitoring` to sweep at the depth each tier earns, `alternatives-map` if a competitor is missing from Section 3. Offer once to schedule a quarterly `shifts` check: it saves a record, never writes the brain, and a quiet run says "No tier changes since [date]".

### Step 11: Learning Close

End every completed session by appending one block to `/context/skill-sessions.md` (create it with its header if missing, format in `product-marketing-context/.claude-plugin/skill-sessions-format.md`). Write it directly, without asking.

```yaml
type: execution
skill: market-command-matrix
session_date: [YYYY-MM-DD]
pattern: [one falsifiable statement about what happened this session, or "none"]
source: [surprised / wrong / missing / N/A]
```

## Outputs

- **Files written:** `/context/market-matrix/YYYY-MM-DD-HHMM.md` (scores, tiers, cut-offs, overrides, shifts, evidence log). `/foundation/brain.md` Section 3: one appended block, only after confirmation. `/context/skill-sessions.md`: one block per session. Possibly one appended `skipped` block in `/foundation/gaps.md`.
- **Chat output format:**

```markdown
# Market Command Matrix · [category] · [date]
Survey: n=[n], floor [floor] · Weights [..] · Cut-offs: mindshare above [x], resources 4+
| Competitor | Mindshare | Resources | Tier | Effort it earns | Plays | Flag |
[Quadrant chart: drawn inline where a visual tool exists, otherwise the Mermaid block saved in the record]
## Changes since [date]
## Overrides active
## Held
Gate: [n] of [n] · open questions
```

- **External side effects:** None. The survey is drafted, never sent. Connectors are read-only.

## Quality Gate

Runs after the matrix is built and before it is shown. Surface failures before delivering, never after.

| Check | Pass = |
|---|---|
| Unaided asked first | The unaided question was open and asked before any list; otherwise it is counted as aided |
| Floor respected | n is stated and at or above the floor; below it the record is `held` with no tiers |
| Resources sourced | Every resource score has a named dated source or `[A]`; none from memory |
| Defaults disclosed | Weights and cut-offs are shown and labelled house default |
| Tier matches quadrant | High mindshare + high resources = All Out Attack; low + high = Monitor; high + low = Harvest; low + low = Ignore |
| Overrides complete | Every override has a reason, a source and an expiry date, and none is expired |
| Edges flagged | Competitors near a cut-off are marked |
| No personal data | No respondent-level rows, names or emails in any file |
| Write-back honest | Brain note shown as exact text and confirmed, or "none proposed" |
| Chart matches table | Every tiered competitor is on the chart in the quadrant its tier names; a competitor on the median is labelled as such; every point label is plain letters, digits and spaces |
| Learning Close ran | `/context/skill-sessions.md` has a new block for this session |
