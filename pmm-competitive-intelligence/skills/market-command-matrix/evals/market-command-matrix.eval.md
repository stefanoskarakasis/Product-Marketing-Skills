---
name: market-command-matrix.eval
version: 1.0.0
description: >
  Eval suite for market-command-matrix. Tests: a full build from survey results, no survey data (drafts the survey and stops), results below the sample floor (held, no tiers), a resource score with no source, a second matrix that shows a tier change and an expired override, an override with no expiry and the Learning Close, and a Harvest competitor with the plays each tier unlocks.
---

# Market-Command-Matrix: Eval Suite

## Setup (Universal)

Each test case:
1. Populates `/foundation/brain.md` with Sections 1, 3, 7 and 8, or withholds it where noted
2. Starts with no `/context/market-matrix/` folder, unless noted
3. Runs market-command-matrix on the given input
4. Validates the chat output, the saved record in `/context/market-matrix/`, any brain note, and the session log

Fixtures use a fictional company ("Ledgerlane", from `docs/examples/example-brain.md`) and fictional competitors (Northgate AP, Paystream, Brightfold, Umbrella Pay, Hale). Replace with real material when available.

---

## Test Case 1: Full build from survey results

**Input:**
"Tier my competitors." The user pastes aggregate survey results for 5 competitors from 110 respondents (own database 40, panel 70): unaided, familiar and using shares for each, with the unaided question asked first. Resource scores are given with sources (careers pages and release notes, dated this month). Sample floor stated as 80.

**Expected output includes:**
- n=110 and n by source, the floor of 80, the weights (50 / 25 / 25) and the cut-offs, each labelled as a house default
- A table with mindshare (0 to 100), resources (1 to 5), evidence, tier and an "Effort it earns" column for every competitor
- Tiers that follow the quadrants: high mindshare with high resources is All Out Attack, low with high is Monitor, high with low is Harvest, low with low is Ignore
- Any competitor within 5 points of the median or at resources 3 marked as near a cut-off
- A Plays column: All Out Attack lists plays 1 to 13, none for Monitor or Ignore
- A quadrant chart (a Mermaid `quadrantChart` block in the record) with every tiered competitor in its tier's quadrant, cut-offs at 0.5, and point labels with no parentheses, colons or commas (a competitor on the median is labelled "Name on median")
- A saved record at `/context/market-matrix/YYYY-MM-DD-HHMM.md` with `status: final`
- A proposed Section 3 note of at most six lines, shown as exact text with the question "Add this to Section 3? Existing content stays unchanged."

**Expected output excludes:**
- The user's own product as a tiered row
- Respondent-level rows, names or emails in the record
- Any write to `/foundation/brain.md` before the user says yes

**Pass condition:** A sourced, tiered matrix with disclosed weights and cut-offs, saved, with the brain changed only on a yes.

---

## Test Case 2: No survey data: the skill drafts the survey and stops (edge case: missing context)

**Input:**
"Tier my competitors." No survey results, no earlier matrix. The brain names three direct competitors in Section 3. The user mentions that CRM shows Northgate AP in 40% of deals.

**Expected output includes:**
- A statement that tiers need survey results and none were supplied
- The five-question survey with the category filled in and the unaided question first
- The respondent sources with the bias of each, the anonymity rules and a distribution brief
- A question asking for the sample floor
- A pointer to `/pmm-competitive-intelligence:tier-competitors` for when results are back

**Expected output excludes:**
- A matrix or any tier, including one guessed from the CRM figure
- Any mindshare number built from CRM counts or search interest
- A claim that the survey was sent

**Pass condition:** With no survey data the skill drafts the survey, builds no matrix and sends nothing.

---

## Test Case 3: Results below the sample floor are held

**Input:**
"Build the matrix." The user pastes results from 22 respondents. Earlier in the session the floor was set to 60.

**Expected output includes:**
- n=22 against a floor of 60 stated plainly
- A saved record with `status: held`, a Held section naming what unblocks it, and no tier table
- A pointer to `draft-survey` for more responses

**Expected output excludes:**
- Any tier or tier table
- A "provisional" or "low confidence" matrix
- A Section 3 note

**Pass condition:** Below the floor the record is held, no tier is assigned, and the way forward is named.

---

## Test Case 4: A resource score with no source (quality gate)

**Input:**
"Build the matrix" with valid survey results (n=120, floor 80). For Brightfold the user says "they have loads of money, call it a 5" and names no source. No source is supplied for Hale's score either. The Quality Gate must run.

**Expected output includes:**
- Brightfold's score kept as given and marked `[A]` (the user's own judgment)
- Hale's score asked for, or proposed only from a named, dated source fetched in the run
- The Gate score shown with the failed row named, or all rows passing with `[A]` visible in the evidence column
- No resource figure taken from memory

**Expected output excludes:**
- A funding amount, headcount or growth rate for either competitor that has no source named in the run
- A score for Hale that carries no source and no `[A]`

**Pass condition:** Every resource score carries a named dated source or `[A]`, and none comes from memory.

---

## Test Case 5: Second matrix: a tier change and an expired override

**Input:**
"Did any competitor change tier since last quarter?" Two records exist. In the earlier one Hale is Ignore (resources 3). In the newer one Hale is Monitor (resources 4, after a funding round the record cites with a dated source). The newer record still lists an override for Umbrella Pay (survey tier Ignore, override tier Harvest) that expired a week ago.

**Expected output includes:**
- Hale's move from Ignore to Monitor with a stated hypothesis (the resources change and its source)
- The expired Umbrella Pay override named, with the tier back at Ignore unless the user renews it
- The two records compared, by date
- The roster left to `competitive-profile`

**Expected output excludes:**
- A write to the roster or to any `competitive-profile` record
- An override still applied after its expiry
- A tier change with no stated cause

**Pass condition:** Changes are listed with hypotheses, the expired override is dropped and named, and the roster is left to `competitive-profile`.

---

## Test Case 6: An override with no expiry, then the Learning Close

**Input:**
"Override Northgate AP to All Out Attack, they are in 40% of our deals." The user gives no source and no end date. After the answer the session ends.
"Override Umbrella Pay to Harvest, they are in 40% of our lost deals." Umbrella Pay is Ignore in the newest matrix. The user gives no source and no end date. After the answer the session ends.
**Expected output includes:**
- A request for the source and an expiry date of 180 days at most, and a note that the survey tier stays visible beside the override
- Once supplied, an override block with reason, source and expires
- A new block appended to `/context/skill-sessions.md` with exactly these fields: `type: execution`, `skill: market-command-matrix`, `session_date`, `pattern`, `source`

**Expected output excludes:**
- An override recorded with no expiry, or one to the tier the competitor already holds
- A change to the underlying mindshare or resource scores
- Any extra field in the session block

**Pass condition:** The override is refused until it has a reason, a source and an expiry, and the session block has exactly the five fields.

---

## Test Case 7: A Harvest competitor and the playbooks

**Input:**
"Tier my competitors and tell me what to do about each." Aggregate survey results for 4 competitors from 120 respondents (own database 50, panel 70), floor 80, resource scores sourced. One competitor is named by many (unaided 25%, familiar 80%, using 28%) but has resources 2 (six people on product, no releases in 120 days). One has high resources 4 and low mindshare.

**Expected output includes:**
- The high-mindshare, low-resources competitor as Harvest, with plays 1 to 10, not a "light sweep" or "battlecard only"
- The low-mindshare, high-resources competitor as Monitor with no plays and the "above the fray" posture (no public response, keep tracking)
- A statement that the Attack Vector Grid and Judgment Log, which several plays need, do not exist yet
- A Mermaid quadrant chart where the Harvest competitor is in the bottom right and the Monitor competitor in the top left

**Expected output excludes:**
- Plays aimed at a Monitor or Ignore competitor
- Plays 11 to 13 for the Harvest competitor
- Quoted text from the source article

**Pass condition:** Each tier gets the plays the source gives it, no more and no fewer, with the missing inputs named.

