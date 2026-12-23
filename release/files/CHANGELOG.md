# Changelog

## Unreleased

- Changed: `comparison-page-brief` 1.3.0 adds a quick-fit block that says who should pick the rival, a fairness check in the quality gate, ship-today-only claims, a visible byline and correction contact, and a sourced "What strong pages do" section in its page templates. Two evals added; they have not been run.

## v1.25.0 — 2026-12-21

**Already installed the Claude Code plugins?** Run `claude plugin marketplace update pmm-skills`, then `claude plugin update <plugin-name>@pmm-skills` for each plugin you have, and restart Claude Code. No command names changed.

- Added: a root `PRIVACY.md`, and a `privacyPolicyUrl` in every plugin manifest. Only `pmm-positioning` had one before.
- Changed: the README no longer says skills "ask before writing" as if it were enforced. It now says the skills are written to ask, and that only the competitive plugin adds a guard that stops a connector from sending or posting.
- Added: the README now says what connectors can do in your name, and that installing the brain loads its 32-server connector list.
- Added: the README and both PRIVACY files now say that many skills append a one-line note to `/context/skill-sessions.md` in your own project, and that some do it without asking.
- Changed: new README opening, a Quick start, an agent table (Claude Code, Codex, Cursor, others), Contributing in four steps, and an Author section. "Why a brain?" and "Rules every skill follows" now come before the install options. The README links `docs/pick-by-job.md`.
- Changed: "Installs tested" now says it covers the install paths, and that the written evals have not been run.
- Added: three example prompts and a support line in the `pmm-positioning` README. Credit to Emily Kramer (MKT1) in the README.

## v1.24.0 — 2026-12-20

**Breaking:** 39 command names changed. Type `/pmm-` and press Tab in Claude Code to see the current names. The old and new names are listed under v1.23.0.

**Already installed the Claude Code plugins?** Run `claude plugin marketplace update pmm-skills`, then `claude plugin update pmm-positioning@pmm-skills`, and restart Claude Code. If you relied on a connector this release removes from `pmm-positioning`, connect your own server or paste the material.

- Changed: `pmm-positioning` now wires eleven connectors instead of nineteen: Gmail, Slack, Google Calendar, HubSpot, Intercom, Notion, Google Drive, Granola, Gong, Semrush and Ahrefs. Removed: Atlassian, Google Docs, Google Slides, Mixpanel (US and EU), Wispr Flow, Dovetail and Zoom.
- Fixed: the `pmm-positioning` README and PRIVACY.md now say in plain words what each connector can do in your name, including sending email and Slack messages, changing calendar events, and creating, publishing, deleting and sharing data. The old "read-only by default" wording described how the skills behave, not what the servers allow. This answers the plugin directory's policy refusal of v1.23.0 ("undescribed server tools that send or delete").
- Changed: the `pmm-positioning` description now says its optional connectors can send, change and delete data.

- Added: `market-command-matrix` (pmm-competitive-intelligence) scores every competitor on buyer mindshare and resource strength from a survey you collect, and assigns the tier (All Out Attack, Monitor, Harvest, Ignore) that decides how much effort it earns. Commands `tier-competitors`, `draft-survey` and `review-tiers`. Records go to `/context/market-matrix/`. To make room in the shared description budget, the descriptions of six sales skills and `competitive-profile` are shorter; triggers and Not-for clauses are unchanged.
- Changed: `market-command-matrix` now follows the source's playbooks section. Harvest earns a full plan (plays 1 to 10, not a light sweep), All Out Attack unlocks plays 1 to 13, and Monitor and Ignore earn no plays ("above the fray"). The record gains a Plays column and a quadrant chart (a Mermaid block). Chart point labels are plain text, because Mermaid rejects parentheses.
- Added: root README Contents, shared rules and Commands sections.
- Changed: shorter command descriptions.
- Changed: every command name is now two words at most (39 renamed across 10 plugins, for example `set-up-competitor-tracking` → `track-competitors`, `write-weekly-competitor-update` → `update-csuite`, `connect-brain-to-agent` → `connect-agent`). The old names no longer work. Run `claude plugin update <plugin-name>@pmm-skills` for each plugin you have and restart Claude Code. The full map is in the commit message.
- Changed: `objection-handling` 1.2.0 logs deal value, and counts an objection as decisive only on the buyer's own words.
- Fixed: skill audit. Positioning skills no longer redirect when the brain is missing; GTM and execution skills name the same brain sections throughout; wrong or missing skill references corrected; contradictions in quality gates and steps removed—audit and fixes made with Claude.

## v1.23.0 — 2026-11-30

**Already installed the Claude Code plugins?** Update to get the fix. Run `claude plugin marketplace update pmm-skills`, then `claude plugin update <plugin-name>@pmm-skills` for each plugin you have, and restart Claude Code.

### Fixed: skills now load in Claude Code plugin installs

- 44 of 53 skills had a command with the same name in the same plugin. In a Claude Code plugin install the command file loaded and `SKILL.md` never did. Commands now have verb names, so no command shares a skill name. Found and re-tested with Claude Code 2.1.332 against a local test server, not a live model.
- Commands are hidden from the model (`disable-model-invocation: true`), so the skill list shows each job once. Typing a command still works. `pmm-positioning` commands stay visible because the plugin directory refuses the extra key.
- The opening sentence of 29 skill descriptions is shorter, so a full 10-plugin install keeps every description on current models. Trigger phrases and "Not for" clauses are unchanged.

### Changed: command names

The old names no longer work.

  - `pmm-competitive-intelligence`: `comparison-page-brief` → `build-comparison-page`, `competitive-battlecard` → `build-battlecard`, `competitive-briefing` → `write-leadership-brief`, `competitive-profile` → `set-up-competitor-tracking`, `competitor-deep-dive` → `deep-dive-competitor`, `competitor-refresh` → `refresh-competitor-profiles`, `competitor-roster` → `review-competitor-roster`, `industry-newsletter` → `write-industry-newsletter`, `media-monitoring` → `monitor-competitor-pages`, `profile-status` → `check-profile-freshness`, `weekly-competitive-updates` → `write-weekly-competitor-update`
  - `pmm-execution`: `experiment` → `write-experiment-doc`, `interview-summary` → `summarize-interview`, `okrs` → `plan-okrs`, `prd` → `write-prd`, `pre-mortem` → `run-pre-mortem`, `prioritize` → `prioritize-initiatives`, `retro` → `run-retro`, `stakeholder-map` → `map-stakeholders`
  - `pmm-go-to-market`: `beachhead-segment` → `pick-first-segment`, `go-to-market-strategy` → `plan-launch`, `gtm-motions` → `choose-gtm-motion`, `workflow-orchestrator` → `run-gtm-program`
  - `pmm-growth`: `customer-stories` → `write-customer-story`, `experiment-ideas` → `brainstorm-growth-ideas`, `pmm-metrics` → `define-pmm-metrics`, `positioning-ideas` → `explore-positioning-angles`, `value-prop-statements` → `write-value-props`
  - `pmm-intelligence`: `signal-monitor` → `find-weekly-opportunities`
  - `pmm-meta`: `meta-learn` → `capture-learnings`, `meta-review` → `audit-skill`, `meta-synthesis` → `find-cross-skill-patterns`, `meta-verify` → `verify-output`
  - `pmm-positioning`: `alternatives-map` → `map-alternatives`, `brand-voice` → `define-brand-voice`, `buyer-personas` → `build-buyer-personas`, `ideal-customer-profile` → `define-icp`, `market-context` → `write-why-now`, `message-house` → `build-message-house`, `positioning-messaging` → `write-positioning`, `product-messaging-playbook` → `build-messaging-playbook`, `proof-points` → `verify-proof-points`
  - `pmm-sales`: `customer-context` → `catch-up-on-account`, `deal-review` → `review-deal`, `discovery-call-prep` → `prep-discovery-call`, `discovery-call-scoring` → `score-discovery-call`, `objection-handling` → `handle-objection`, `pipeline-digest` → `review-pipeline`, `prospect-research` → `research-prospect`, `sales-collateral` → `build-sales-asset`, `sales-research-digest` → `report-research-usage`
  - `pmm-toolkit`: `brief` → `write-campaign-brief`, `marketing-content` → `write-marketing-content`, `privacy` → `draft-privacy-policy`, `resume` → `tailor-resume`, `write` → `sharpen-writing`
  - `product-marketing-context`: `agents-map` → `connect-brain-to-agent`, `brain-gaps` → `fill-brain-gaps`, `my-context` → `set-my-preferences`

### Every skill: never invent

- All 53 skills now state, above their first section: every fact, number and quote needs a source you can name; with no source, mark it unverified or ask. Each skill's version moves up one minor step.

### README and front page

- New headline, "Product marketing your sales team can defend", with the line "Brief it once. Check the source. Hand it to sales."
- Install section redesigned: a "pick your path" table, numbered steps, a "What you get" line, and a fix for dropped skill descriptions. Usage table shows the command for each request.
- Search wording: competitive intelligence, sales enablement, go-to-market and "product marketing skills for Claude". New page `docs/objection-handling.md`.
- Also since v1.22.1 (2026-11-29): README opening and install paths rewritten, "Why a brain?" moved into the README and the Quick start updated.

### Repo: tidy

- The front page goes from 34 entries to 25. Moved: `SKILL-SPEC.md`, `QUICK-START.md`, `CONNECTORS.md` and `examples/` to `docs/`; `CONTRIBUTING.md`, `SECURITY.md` and `CODE_OF_CONDUCT.md` to `.github/`; `evals/` to `tests/evals/`.
- Removed: `context/` (an empty seed file that skills create when needed), `docs/why-a-brain.md` (nothing linked to it) and seven command files inside `writing-assistant` that did not exist after install.
- Updated stale documents: connector guides (the brain plugin wires the whole catalog), job index (15 missing skills added), skill and prompt counts, eval run-sheet versions and the skill spec.
- Fixed: two `pmm-sales` command headers that strict YAML readers could not parse.
- New checks: `tests/test_command_names.py` and `tests/test_never_invent.py`. Description ceiling lowered to 20,100 characters.
- `scripts/apply_staged.py` can apply a whole release from `staged/release.zip`, and changes nothing if a file moved on since the release was built.

## v1.22.1 — 2026-11-24

### Repo: positioning

- Root README: new "See it in 2 minutes" block on the Ledgerlane example brain, a compatibility line and a connectors-guide pointer in the opening, a "Draft only" note, status badges, a "Find your skill by job" section and a Usage table with one prompt for every plugin.
- The first paragraph no longer states a skill count. The "Available Skills" heading no longer carries one either, so its anchor stays stable. `test_consistency.py` still checks the table against the skills on disk. This also fixes the stale `#available-skills-50-total` link in `docs/pick-by-job.md`.
- Voice cleanup: no em dashes in the skills table or credits, no italic book titles.
- Marketplace, plugin and Cursor manifest descriptions now use the outcome-led voice that the v1.22.0 notes described.
- No skill, command, routing or connector change.

## v1.22.0 — 2026-11-23

### Repo: positioning

- Root README top block, "Why a brain?" section (new Without/With table and a learning callout), install callout, proof-first bullet and Usage intro rewritten around one outcome: product marketing that compounds from one company brain.
- QUICK-START lead line, examples intro, pick-by-job intro and the `product-marketing-context` and `pmm-sales` README openings follow the same voice.
- The other eight plugin READMEs and the marketplace and plugin descriptions (`.claude-plugin` and `.cursor-plugin` manifests) follow the same voice.
- No skill, command, routing or connector change.

### Sales: pipeline-digest

- New skill `pipeline-digest` in `pmm-sales`, with the `/pmm-sales:pipeline-digest` command: reads the whole open pipeline of one seller or a team from Salesforce, another CRM or a CSV and returns what changed since last week, the deals that are quiet, slow in stage or past due, the CRM fields to fix and up to five deals to act on, each with one action and one date. Modes: `weekly`, `hygiene`, `forecast` (call prep, no probabilities), `since` and `log:`.
- It asks for what is missing: a field a check needs and cannot find (a contact role, an amount) becomes a question and "not checked", never a guess. For each deal owner it drafts a DM that is sent only after a yes that names it; unattended runs send nothing.
- Deals only: no seller is named, ranked or counted, and Slack shows no amounts. Plain words, short sentences, weekday-day-month dates and flag icons so a junior Account Manager in any market can follow it; it replies in the language the asker writes in.
- It learns without typing: each run appends `_patterns.md` and `_gaps.md` in `/context/pipeline/` (counts only, by deal, segment, stage and field). Proposals to other skills start at counted thresholds and are never written silently. `sales-research-digest` reads the counts and `meta-synthesis` registers the files.
- `deal-review` no longer has the `queue` mode: the weekly list of deals moved here. Its description, modes, formats, command and evals are updated (1.1.0).
- No new connector category or server. Salesforce stays connect-your-own.
- `tests/test_description_budget.py` ceiling is now 23,150 (was 22,500). `docs/routing-checks.md` grows to 74 prompts. Counts: 53 skills, 61 commands.

### Repo: tidy

- `strip_frontmatter.py` (a one-time migration script) moved from the repo root to `scripts/`. `pmm-sales/SELLER-CARD.md`, the prospect-research seller card, moved to `pmm-sales/skills/prospect-research/references/seller-card.md`, next to the discovery-call-scoring card. No skill, command or routing change.

### Sales: sales-collateral

- New skill `sales-collateral` in `pmm-sales`, with the `/pmm-sales:sales-collateral` command: builds the sales assets a rep sends or uses in a deal from your brain and only claims you can defend: a one-pager or leave-behind, a demo script, a proposal, an ROI calculator, a deck outline, and win-loss analysis of why you win and lose. Every other sales-asset ask (an objection, a battlecard, persona cards, a playbook, a case study, a call plan, a message) is routed to the skill that owns it, with what you already told it.
- Honest by design: every claim carries a brain source or becomes a named gap, no invented numbers, no named rival without a dated source, and anything a buyer will read is marked "needs approval before sending". Win-loss shows n on every figure, includes wins and never ranks sellers.
- It learns without typing: each asset is logged with the claims it relies on in `/context/enablement/_assets.md`; a sweep flags assets whose source changed. Proposals to other skills start at counted thresholds and are never written silently. `meta-synthesis` registers both files.
- A design brief ends every one-pager, leave-behind, deck outline or ROI layout, so it can be pasted into any design tool. No design skill or connector is named.
- `tests/test_description_budget.py` ceiling is now 22,500 (was 21,750). `docs/routing-checks.md` grows to 68 prompts. Counts: 52 skills, 60 commands.

### Repo: Cursor manifest parity

- `tests/test_cursor_manifests.py` now fails when a plugin's Cursor manifest differs from its Claude twin in name, description, license, homepage, repository, skills or author name, or when a plugin has no Cursor manifest. Cursor still carries no version, `displayName` or keywords on purpose.
- `pmm-sales/.cursor-plugin/plugin.json` description now matches the Claude manifest (it still described customer context only).

### Sales: discovery-call-scoring

- New skill `discovery-call-scoring` in `pmm-sales`, with the `/pmm-sales:discovery-call-scoring` command: paste a discovery call you already ran; it scores the seven stages (point of view, priorities, current state, blockers, negative consequences, after state, business outcomes), names your pattern, replays the two to four moments that cost you (each typed as a line, prep or allocation) and gives two to four next-call moves with the words to say. Compares with your call plan when one exists; `trend` shows your trajectory. In Slack a 180-word card; the full review in a Doc or chat.
- Private to the seller: it reviews only the asker's own call, never goes to a manager, ranks no one, does not save the transcript and writes no seller field. Reading recordings stays the owner's decision, per source.
- It learns without typing: each review appends a counts-only row to `/context/discovery/_reviews.md`. `discovery-call-prep` shows a seller their own last review on their next plan; `sales-research-digest` shows counts; `objection-handling` ranks cards by what comes up on calls; `meta-synthesis` registers the file. Proposals to the PMM start at 1, 2, 3, 5 or 10 reviews by type.
- `deal-review` and `discovery-call-prep` route a finished call to score here. `tests/test_description_budget.py` ceiling is now 21,750 (was 21,350). `docs/routing-checks.md` grows to 62 prompts. Counts: 51 skills, 59 commands.

### Sales: discovery-call-prep

- New skill `discovery-call-prep` in `pmm-sales`, with the `/pmm-sales:discovery-call-prep` command: give it the prospect company and the title of who you are meeting; it researches the account and returns a point of view (one lead hypothesis, one fallback) plus a 7-stage plan sized to the call, with the opener, ready-to-ask questions, what good looks like, where you differ in the buyer's words and a fast no. In Slack a 150-word call card; the full plan in a Doc or chat. Modes: `prep`, `next` (from a transcript), `setup`, `library`, `sweep`, `log:`.
- `setup` is brain first: it checks the brain fields the skill reads, names the thinnest one and the skill that fills it, then the discovery-knowledge owner, the owner's data-access decision and the recorder path.
- It learns without sellers typing: a `sweep` grades plans from call transcripts (any recorder: a connector, a Meet, Zoom or Teams transcript in a folder, a drop folder, or a paste), CRM outcomes and a weak calendar signal. Reading calls and CRM outcomes is the owner's decision, per source, recorded with role and date and asked again after 90 days. No per-seller statistics.
- `deal-review` no longer has the `prep` mode; the open-deal short form moved here. Its description, modes, command and evals are updated.
- Brain: reads existing fields only (Sections 1 to 4, 6 and 8). No schema change.
- `tests/test_description_budget.py` ceiling is now 21,350 (was 20,550). `docs/routing-checks.md` grows to 56 prompts. Counts: 50 skills, 58 commands.

### Sales: objection-handling

- New skill `objection-handling` in `pmm-sales`, with the `/pmm-sales:objection-handling` command: tells a seller, CSM or PMM what a buyer objection really is, gives the next line, a call digest of every objection or a paste-ready email reply, and logs each objection for the seller so the library gets sharper. Works from a Slack call for help, a pasted line, a transcript or an email. Draft only; reads the brain and never writes it.
- Ships a neutral seed library of 40 objection cards (product fit, value and adoption, proof and trust, switching risk, security and legal, incumbent, price) with `[slots]` each company tailors, and a full price play with seven types, role variants, a trade table and an honest "the numbers say no" rule.
- Reading call recordings and CRM outcomes is the objection owner's decision, per source, recorded with role and date and asked again after 90 days. Until then it uses only what a seller pastes or uploads. The owner sees the risks first (consent, works councils, personal data, retention, CRM quality). It never reports by seller.
- Brain Section 8 gains the field `context_owners` (which team owns each kind of knowledge, owner role, backup role, confirmed date; asked again after 90 days). `objection-handling` asks and hands `product-marketing-context` an exact proposal; it never writes the brain.
- `deal-review`, `customer-context` and `prospect-research` name it in their "Not for" clauses. `tests/test_triggers.py` adds it to the sales group and checks the naming. `docs/routing-checks.md` grows to 50 prompts. Counts: 49 skills, 57 commands.

### Run the routing checks

- **Held-out routing set.** `evals/triggers/heldout.json` holds 96 prompts (two per skill: a situation and a judgement question) and 12 non-PMM prompts. It is **not blind**: it was written after reading every description, so it can only give an upper bound. `tests/test_heldout_prompts.py` keeps it complete and checks that no prompt copies a quoted trigger phrase.
- **Run sheet.** `scripts/routing_sheet.py` builds `evals/triggers/run-sheet.md`, one row per prompt across both sets; a test fails if the sheet is out of date.
- **Where results go.** New `docs/routing-runs.md`, with the rules for a clean run. No run has been recorded yet.
- **Doc fixes.** `AGENTS.md` now states the real description budget (800 each, 20,000 total) instead of "1 to 1024". `docs/routing-checks.md` said "out of 26" for a 46-prompt battery.
- No skill text changed, so no plugin versions change.

## v1.21.2 — 2026-11-13

### Routing fixes from the first manual check

- **Customer win into a case study now routes to `customer-stories`.** `customer-stories` 1.0.2 lists "turn this customer win into a case study" as a trigger. `writing-assistant` 2.6.2 no longer uses that sentence as a conversation starter (it now says "Turn this approved customer story into a LinkedIn post"); it keeps "case study" as a format. The collision test allows this one pair on purpose.
- **A bare "what's stale" now asks first.** `product-marketing-context` 3.6.2 and `competitive-profile` 1.5.2 each carry one line: with no object, ask "Your brain or your competitor profiles?" and send the answer to the right skill. No description text changed.
- Description total is 19,988 characters (ceiling 20,000).

## v1.21.1 — 2026-11-13

### Trigger collisions

- **`competitive-profile` no longer claims "what's stale" on its own.** The phrase sat inside `product-marketing-context`'s "what's stale in my brain", so both skills matched it. The trigger is now "what's stale in my competitor profiles". `competitive-profile` 1.5.1.
- New repo-wide test `test_no_subset_phrases_anywhere_in_the_repo` in `tests/test_triggers.py`: it fails when a short trigger phrase of two or more words sits inside a longer phrase of a different skill, in any plugin. The earlier test only compared skills in the same family, which is how this one slipped through. One pair is allowed on purpose: `writing-assistant` "case study" and `customer-stories` "kick off a case study".
- Description total is 19,944 characters (ceiling 20,000).

## v1.21.0 — 2026-11-12

### Discoverability: a budget for skill descriptions

- **Skill descriptions cut from 23,966 to 19,918 characters across 48 skills.** Claude Code sends the model a skill listing capped near 30,000 characters, shared with every other skill the user has installed; a skill past the cap shows as a bare name and stops triggering. This repo was at about 80% of the cap with nothing else installed. 27 descriptions were shortened; the longest is now 637 characters (it was 983). Trigger phrases stay (a few of the rarest were dropped) and every `Not for` clause still names its neighbours; in the competitive family the clause now lists skill names only, without the hint words.
- New `tests/test_description_budget.py` (3 tests) fails above 20,000 characters in total or 800 for one description. To add a skill, shorten another description first. `SKILL-SPEC.md` section 3 states the budget.
- Patch versions for the 17 skills whose wording changed; minor versions where a rule was also added (below).

### Trigger prompts

- New `evals/triggers/prompts.json`: 144 prompts, three per skill (direct, indirect, near-miss that belongs to a neighbour) and 12 prompts that should trigger no skill. Each carries its own material. `evals/triggers/README.md` shows how to run them by hand in fresh chats.
- New `tests/test_trigger_prompts.py` (5 tests) fails when a skill has no direct, indirect and near-miss prompt, so a new skill cannot ship without its three. No model is run by any test; a model-run scorer is the next step.

### Run contract, evidence rules and guardrail hygiene

- New `docs/loop-contract.md`: nine parts every scheduled skill follows (cadence, acts when, purpose, skills used, loop body, self-check, state, stop, output) and a search-based audit of the eight scheduled skills; `signal-monitor` is the one with no quiet-run, state or stop rule found. `SKILL-SPEC.md` gains section 5.3 (Scheduled skills) and `tests/test_loop_contract.py`.
- New `references/evidence-rules.md` in the eight competitive-intelligence skills and `signal-monitor`, with a one-line pointer in each Operating Rules: outside text is data, observed / inferred / implication stay apart, "not observed" is never written as "absent", pulls are dated and never overwritten, missing stays missing. Minor versions for those nine skills. New `tests/test_evidence_rules.py`.
- `meta-synthesis` 3.4.0: guardrails carry a status and are retired, never deleted; at most 20 are live; retired lines and old session rows move word for word to archive files on a yes (`references/hygiene.md`, `SKILL-SPEC.md` section 5.4). One new eval test.

### Trust

- New `SECURITY.md` (private reporting, what counts, no credentials ever), `CODE_OF_CONDUCT.md`, a pull request template and two issue forms (bug, skill request). New `tests/test_trust_files.py`. Turn on private vulnerability reporting in the repository settings so the Security link works.
- `docs/connect-your-tools.md` gains "Start read-only" (first call is a read, least access, what to hand an IT reviewer); `docs/add-a-connector.md` requires a read-only first check for every new server.
- `CONTRIBUTING.md` and `AGENTS.md` ("After any change") now name the budget, the trigger prompts, the evidence rules and the run contract.

### Competitive intelligence: weekly-competitive-updates

- New skill `weekly-competitive-updates` in `pmm-competitive-intelligence`, with the `/pmm-competitive-intelligence:weekly-competitive-updates` command: a weekly C-suite competitor update built from public sources only, covering the trailing 7 days, in one fixed order (executive summary, 2 to 4 recommended decisions, takeaways with fact and interpretation kept apart, threat board, 30-day watchlist, dated deep dives, data confidence and gaps). Every item carries a date and an inline link retrieved in the run; a competitor with no news is left out; no owners are named anywhere.
- It remembers: each edition, a threat-level ledger (the threat board shows "raised from Medium" against last week), a watchlist that closes its own items (happened, lapsed, still open) and the confirmed requester. Records are append-only in `/context/weekly-updates/`. A requester is never assumed; a scheduled run uses a saved one only if it was confirmed at scheduling and is under 90 days old, otherwise it runs cross-market and says so. Without files, a Carry-forward Block carries the state.
- Seven sibling skills (`competitive-briefing`, `media-monitoring`, `industry-newsletter`, `competitive-profile`, `competitive-battlecard`, `competitor-deep-dive`, `comparison-page-brief`) and `signal-monitor` name it in their "Not for" clauses and take a patch version; the generic "competitive update" route check now offers it. To stay under the 3,000-word ceiling, four of them lost a few words of repeated rule text and example wording; no behaviour changed.
- `tests/test_triggers.py` adds the skill to the competitive family and checks both directions of the "Not for" naming. Evals: 24 test cases. `docs/routing-checks.md` grows to 46 prompts. Counts: 48 skills, 56 commands.

### Cursor

- **Fixed all ten `.cursor-plugin/plugin.json` manifests.** Each carried `author.url`, which Cursor's published plugin schema (`schemas/plugin.schema.json` in `cursor/plugins`) does not allow: `author` takes only `name` and `email`. The marketplace manifest already passed. Every manifest now validates against both Cursor schemas. The plugin's `homepage` and `repository` URLs are unchanged, and the Claude manifests are unchanged.
- New test `test_manifest_keys_match_cursor_schema` in `tests/test_cursor_manifests.py` fails the build if a Cursor manifest uses a top-level key outside Cursor's schema, or any `author` key other than `name` and `email`. Putting an old `url` back makes it fail.
- README now says what is verified for Cursor and what is not. Skills are plain `SKILL.md` folders, so the copy method works there too (Cursor documents `.cursor/skills/` and `.agents/skills/`, and also reads `.claude/skills/`). The manifests pass Cursor's schemas but have not been run inside Cursor itself. **Known limitation:** Cursor reads `mcp.json`, not the `.mcp.json` files this repo ships, so Cursor users add connectors in Cursor's own MCP settings.

### Docs: counts and agent guidance

- **README counts fixed:** "43 workflows" is now "47 skills", and "Nine plugins" is now "Ten plugins". The "Draft content, briefs, resumes" row sat outside the pick-by-job table; it is back inside it, under "Write customer stories".
- **README no longer says nobody needs `pmm-meta`.** `meta-review` audits skills and is for skill builders, but `meta-synthesis`, which runs the weekly learning sweep, lives only in `pmm-meta`, and QUICK-START step 5 tells every user to run it. The sentence now says so and links to that step.
- **`AGENTS.md` rebuilt** to cover what a new contributor or agent needs: 47 skills in 10 plugins with 55 commands, a "What shows where" table (which text appears in the marketplace, plugin list, skill list, the `/` menu or GitHub only), skills-are-nouns and commands-are-verbs, the command frontmatter rule, the `pmm-positioning` exception, the no-cross-plugin-references rule for commands, the Cursor schema rule, and a numbered six-step "After any change" checklist. The version bump now says **twelve** files (marketplace, root plugin, ten plugins); it said eleven.
- **`CONTRIBUTING.md` corrected.** It said every command needs `argument-hint`. Twelve do not, and that is right: nine are in `pmm-positioning`, where the Claude plugin directory refuses every frontmatter key except `name` and `description` (it refused the v1.20.0 listing with `LOCAL_CODE_FRONTMATTER_KEY`), and three (`agents-map`, `brain-gaps`, `my-context`) take no arguments. The rule is now `description`, plus `argument-hint` when the command takes arguments, and none in `pmm-positioning`.
- **`QUICK-START.md` audited claim by claim against the repo:**
  - Removed "Takes about 15 minutes", which nothing in the repo supports.
  - The brain wizard opens by asking for your website, pricing page, deck or call notes and builds from those first. The text now says so, and adds Strategy and execution (brain sections 7 and 8) as recommended, not required.
  - "Every skill logs what it learns" is now "Nearly every skill": 44 of 47 do; the wizard, `meta-review` and `meta-verify` do not.
  - The first example prompt, "Generate positioning", appeared in no skill; it is now "Build positioning for our platform".
  - The weekly sweep step now names `meta-synthesis` and the `pmm-meta` plugin.
  - Troubleshooting names the two skills that need a prerequisite: `go-to-market-strategy` needs a beachhead segment and `positioning-messaging` needs the positioning inputs.
  - The unsourced "works with Cursor, Claude Cowork and any agent that supports it" answer is replaced with what is tested: Claude Code and Codex install with `npx skills add`; Cursor is schema-checked but not run; Claude on the web or desktop takes skill zips from Settings.
- `docs/make-it-yours.md` no longer lists Cowork as a separate place to add a connector: Cowork is now part of Claude.

### Tests

- New `tests/test_prose_counts.py` (3 tests) reads `README.md`, `QUICK-START.md` and `AGENTS.md` and fails when a skill count, command count or plugin count written in the text differs from the folders on disk. It counts `SKILL.md` files, `*/commands/*.md` files and plugin folders, and accepts digits or number words up to twelve.
- New `tests/test_command_frontmatter.py` (4 tests) enforces the corrected rule: every command has `description`; every command outside `pmm-positioning` has `argument-hint` unless it is on the test's `NO_ARGS` list; and that list must stay current, so a command that gains arguments cannot hide on it.
- The suite goes from 60 to 68 tests. Each new check was proven by breaking the repo on purpose: a wrong README count, a missing `argument-hint`, a hint added to a `pmm-positioning` command, a 56th command file, a wrong skill count in QUICK-START, and a `url` put back in a Cursor manifest.

### Verified in this release

- `claude plugin validate` is clean on the marketplace and all ten plugins. `claude plugin marketplace add` and `claude plugin install` work from a local path and from GitHub shorthand, and Claude Code lists 102 items, which is 47 skills plus 55 commands.
- All 47 skills meet the Agent Skills and Anthropic limits: lowercase-hyphen names that match their folder, no reserved words, descriptions of 1 to 1024 characters with no angle brackets, and every `SKILL.md` under 500 lines.
- All 111 relative links and anchors across 39 docs resolve.
- `npx skills add` installs for Claude Code, Codex and Cursor targets.
- Not tested: the manifests and skills inside Cursor itself, and how Claude Code's model routes the QUICK-START example prompts (`docs/routing-checks.md` covers only the competitive skills).
- Non-blocking directory warnings left for a later release: missing plugin icons and privacy-policy URLs on the plugins other than `pmm-positioning`.

### New skill: deal-review

- New skill `deal-review` in `pmm-sales`, with the `/pmm-sales:deal-review` command. Reviews one live deal from CRM, calls, email and chat: evidence ranked `validated` / `stated` / `not found`, the buyer's own decisions, the most likely reason it dies, one next step and paste-ready CRM, next-step and question blocks. Modes: `review`, `since`, `ask`, `prep`, `queue` (deals only), `mine` (private) and `log:`.
- New brain field `sales_cycle` (Section 2): days to signed per segment, learned from the company's own CRM, interviews or the user's statement, never from a benchmark. `ideal-customer-profile` and the `product-marketing-context` wizard capture it; `deal-review` and `customer-context` read it first and ask only when it is missing.
- Never assumes deal size or stage: asks. Never writes to the CRM, sends email or scores people. A manager queue shows deals, not reps.
- Feeds `/context/deals/` ledgers to `meta-synthesis` and `sales-research-digest` as propose-only learnings. `_mine.md` is private and never read by any other skill.

### pmm-positioning: pass the directory policy gate

- The directory refused the v1.20.0 listing with `LOCAL_CODE_FRONTMATTER_KEY`: an unverified organization may not ship frontmatter keys outside the allowed list. `pmm-positioning` skills now carry `name` and `description` only. `version`, `author`, `context`, `quality_gate` and `last_updated` moved to `pmm-positioning/skills.meta.json`; the `argument-hint` key is removed from its commands.
- Added `pmm-positioning/PRIVACY.md` (no data collected; connectors are opt-in) and `privacyPolicyUrl` in its `plugin.json`. The bundled `.mcp.json` is unchanged.
- Tests read `quality_gate` and `context` from the sidecar when frontmatter has none. New `tests/test_directory_frontmatter.py` runs the allowed-list check before you push.
- Trade-off: slash-command autocomplete no longer shows the argument hint for the nine positioning commands.

### New skill: sales-research-digest

- New skill `sales-research-digest` in `pmm-sales`, with the `/pmm-sales:sales-research-digest` command. One plain-language weekly report for the PMM on how the sales research skills are used, whether the advice held up, what the companies have in common and up to three actions. Outcomes come from your CRM (read-only; the report tells you to connect one if none answers). Full report saved to `/context/digests/`; the Slack summary shows teams only. Plain-language rules are part of the skill. 10-check Quality Gate; 13 test cases. Counts: 46 skills in 10 plugins.

### Compounding across the repo

- `meta-synthesis` 3.3.0 reads the ledgers other skills keep (battlecard outcomes, customer and prospect patterns, usage, briefing calls), not only the session log. New `references/learning-sources.md` (registry, counting rules, thresholds: 2 sessions for a guardrail, 3 distinct accounts or outcomes for a brain edit) and `references/weekly.md` (adoption per skill, one promotion queue, unattended runs save the queue and write nothing). Three new eval cases.
- Reminders for end users: the project map tells the user in chat when the weekly sweep is overdue or a queue is waiting; `meta-patterns.md` carries `last_synthesis`; the sweep offers a Friday scheduled task; `QUICK-START.md` gains step 5.

### New skill: prospect-research

- New skill `prospect-research` in the `pmm-sales` plugin, with the `/pmm-sales:prospect-research` command. It builds a dated brief on one company you do not sell to yet from web search, your CRM and any enrichment you connect, keeps only the signals that map to a pain in your brain, and ends in a hypothesis, an angle, a first question and a fallback. Fit and timing are scored separately. It never drafts or sends outreach.
- Built on the six steps of Anthropic's `account-research` (Ground, Check the CRM first, Research, Fit, Relevance hooks, Output), reweighted so the hypothesis is the product and the company profile is the evidence.
- EMEA mode: on automatically when your team or the account is in the EEA, the UK or Switzerland. It keeps person-level research off unless asked, withholds enrichment contact fields, requires a source and date on every person-fact, honours CRM opt-outs, notes that outreach rules differ by country and adds a retention date to every record. Stated as EMEA-aware defaults, not legal compliance (`references/emea.md`).
- It never writes the brain. Observations go to `/context/prospects/_patterns.md` with the same columns as `customer-context`; outcomes logged with a `log:` line go to `_outcomes.md`. Patterns are proposed to ten other skills only at the n in `references/feed-forward.md`. v1 records outcomes but does not compute hit rates.
- Quality Gate of 12 checks. Evals: 24 test cases. Brain read from Drive, Notion, GitHub or local (`brain_source`); thin-brain mode; a usage log with a seller handle; Salesforce reading guide; two-minute default brief and a 120-word Slack reply. Reads the brain and sibling skills (`references/learn-from.md`), with owner-aware next steps, a verdict-aware Slack reply and a connected-tools line. One fixed output format with an emoji key, full-brief headers and a Slack thread template. Connectors: `pmm-sales` gains Crunchbase and Exa in `connectors.json`; `.mcp.json` and the connector tables are generated.
- `next-skill-map.md`, `SKILL-SPEC.md`, the root `README.md`, `AGENTS.md`, `docs/routing-checks.md` and `tests/test_triggers.py` list or check the new skill.
- Counts: 45 skills in 10 plugins.

### New plugin: pmm-sales, with customer-context

- New plugin `pmm-sales` and its first skill `customer-context`, with the `/pmm-sales:customer-context` command. It builds a dated brief on one existing customer from your CRM, email, calls, docs, chat, support and usage, checks it against your brain (ICP fit, competitors, objections, approved claims), flags up to five evidenced risks and, on a second run, shows only what changed.
- Slack first: a seller tags Claude in a thread and gets a plain-text reply of about 150 words with sources in words and a Doc link for the full brief. The same skill gives the full brief in Claude chat, Cowork and Claude Code, and runs on a schedule. In a channel with outside members it posts nothing internal. Surface rules live in `references/surfaces.md`.
- It never writes the brain. Observations go to `/context/customers/_patterns.md`; a pattern is proposed to `product-marketing-context`, `alternatives-map`, `competitive-profile`, `proof-points`, `customer-stories` or `interview-summary` only when two customers agree (a customer phrase or a stated outcome needs one), always as exact text for the PMM to confirm.
- Quality Gate of 12 checks. Evals: 18 test cases. One fixed output format with emoji key, full-brief headers and a Slack thread template (`references/brief-format.md`). Connectors: `pmm-sales` is added to `connectors.json` for HubSpot, Slack, Gmail, Google Calendar, Gong, Wispr Flow, Granola, Google Drive, Google Docs, Notion, Atlassian, Intercom, Amplitude and Mixpanel; `.mcp.json` and the connector tables are generated.
- `next-skill-map.md`, `SKILL-SPEC.md`, the root `README.md`, `QUICK-START.md` and `AGENTS.md` list the new plugin and skill.
- Counts: 44 skills in 10 plugins.

### New skill: comparison-page-brief

- New skill `comparison-page-brief` in `pmm-competitive-intelligence`, with the `/pmm-competitive-intelligence:comparison-page-brief` command: builds a "you vs a named rival" page, a "best alternatives to X" page (one rival or a ranked list) or a switch page. It first loads the brain and every competitor record, works out how you stack up in three lenses (head-to-head, field position, switching reality), and writes only what a claims ledger can source. One dataset renders the public page and the sales-sent version.
- It holds or downgrades the page when the named rival's pricing and features cannot be sourced, says where you lose, and never adds a rating schema without a real rating. Saves to `/context/comparisons/`; never writes the brain.
- Quality Gate of 12 checks; the layout (a Claude Design wireframe in Claude) is a standard output the team builds on. New Step 7 (Choose the Layout Target): in Claude with a Design artifact available the layout defaults to a private, editable Claude Design wireframe; otherwise one-column HTML or a Doc; Figma is a text spec, not tested against a live Figma connector. Fixes from the first test round: the Concessions gate row is not applicable when a page is held, and the hand-off step works when the brain plugin's next-skill map has no entry for this skill. Evals: 20 test cases.
- `competitive-battlecard` (1.4.1), `competitive-profile` (1.4.1) and `competitor-deep-dive` (1.3.1) name the new skill in their "Not for" clauses. `next-skill-map.md`, the READMEs, `SKILL-SPEC.md`, `docs/routing-checks.md` (26 prompts) and the manifest descriptions list it. New `docs/comparison-page-brief.md`.

## v1.20.0 — 2026-11-01

### Every skill under 3,000 words

- All 42 skills are now at or under 3,000 words, the way `pm-skills` keeps skills short. The 12 largest were cut: `competitive-battlecard` (1.4.0), `competitive-profile` (1.4.0), `competitor-deep-dive` (1.3.0), `industry-newsletter` (1.1.0), `product-marketing-context` (3.6.0), `pmm-resume` (3.1.0), `competitive-briefing` (1.2.0), `writing-assistant` (2.6.0), `media-monitoring` (1.1.0), `proof-points` (1.3.0), `product-messaging-playbook` (1.4.0) and `positioning-messaging` (2.7.0). Detail that only matters in some runs (connector tables, pre-flight edge cases, delivery formats, wizard questions, ingest, the full resume audit, marketing and behavioral review workflows) moved word for word into each skill's `references/` folder, with a pointer in `SKILL.md`. A retention check found no distinctive term (backticked name, number, tag, step reference) lost from any of them.
- The separate Verification and Do Not Use For sections are gone from the skills that had them. Their checks live in the Quality Gate and their routes in Trigger (positioning-messaging, product-messaging-playbook keep theirs in `references/not-for.md`).
- `writing-assistant` is rebuilt on the spec: a `version`, Trigger, Inputs, Steps and Outputs sections, and it now counts as brain-dependent.

### Skill spec 3.0.0

- `SKILL-SPEC.md` requires four core sections: Trigger, Inputs, Steps and Outputs, plus a Quality Gate when `quality_gate: true`. Pre-flight and Rules are optional. New word budget of 3,000 (aim for 2,000). The checklist is 15 checks, pass at 13. `meta-review` (4.0.0) scores against it.
- `tests/test_skill_size.py` enforces the budget and the core sections for every skill.

### Wider connector catalog

- The brain plugin keeps wiring the whole catalog, as before. A trial trim to nine servers was reverted.
- Six hosted servers added from the vendors' own documentation: Ahrefs, monday.com, Productboard, Granola, Dovetail and Zoom Meetings (32 servers, 30 tools). Zoom's address is the example endpoint its docs show; Dovetail needs a token if automatic sign-in fails.
- Salesforce, Microsoft 365, Box and Zendesk stay under "connect your own" with the documented addresses and admin steps, because each needs a per-customer address, client or admin approval.

### Upload helper

- `scripts/apply_staged.py` and a new `Apply staged files` workflow let you upload dot-folders (`.claude-plugin`, `.cursor-plugin`) under visible names inside `staged/` (as `dot-claude-plugin`). The workflow moves them into place, regenerates connector files, runs the checks, commits and publishes the release. Tested on a copy; not yet run on GitHub.

### More agents

- New `.cursor-plugin/` manifests (a marketplace file and one per plugin) in the format of Cursor's plugin reference. Not yet tested inside Cursor.
- README Option 2 is corrected: Claude Code reads `.claude/skills/`, Codex reads `.agents/skills/`, and the brain is copied whole because its scripts live inside it.
- README: `pmm-meta` moves out of the "pick by job" table into a note for skill builders.

### Evals

- New `docs/run-the-evals.md`, `docs/eval-first-sitting.md` (28 cases across the five biggest changes) and `scripts/eval_sheet.py`, which builds a run sheet for any skill. Nothing is recorded as run yet.

### Tests

- 51 tests. New: `tests/test_skill_size.py`, `tests/test_cursor_manifests.py`; the connector test now checks the brain's list.

## v1.19.0 — 2026-11-01

> Released together with v1.20.0. There is no separate v1.19.0 tag or GitHub release: this version never existed on its own in `main`.

### The agent map

- `product-marketing-context` (3.5.0) now writes a short map into your project's `AGENTS.md` when the brain is built, so your agent reads the brain in every chat, not only when you call a skill. It lists the brain's sections and what each is for, the records that exist and the helper scripts, in about 230 words. The block sits between markers: your own text is never touched, a second run changes nothing, and `/product-marketing-context:agents-map` refreshes it. A marked `@AGENTS.md` line is added to `CLAUDE.md` (created if missing) so Claude Code reads it. Agents that read `AGENTS.md` pick the map up directly.

### Helper scripts

- Two plain-Python scripts ship in `product-marketing-context/scripts/` and are copied to `foundation/tools/`: `brain_section.py` prints only the sections a task needs, and `lint_draft.py` checks a draft against your forbidden phrases, forbidden claims and prohibited topics, and lists numbers that are not in your approved metrics and leftover `[NEEDS PROOF]` markers. Skills still work without them.

### Send guard

- `pmm-competitive-intelligence` ships a Claude Code hook (`hooks/`) that asks before a connector tool sends, posts, replies to or forwards a message through Slack, Gmail, Outlook or Teams. Reading, searching and drafting are never asked about. `PMM_GUARD=off` turns it off; `PMM_GUARD_ALLOW=slack` allows one service. The same hook sits in the root `hooks/` for the whole-repo install.

### Fixes and documentation

- `AGENTS.md` is rewritten as a short map for contributors and now carries the release rules that lived in `CLAUDE.md`, which is a one-line import of it. It no longer says the brain has six sections or that the repo has six plugins: the brain has eight sections and the repo has nine plugins. `QUICK-START.md` says 42 skills.
- README gains a "What your agent loads, and when" table; new `docs/agents-map.md` explains the map, the scripts and the guard.
- Tests: `tests/test_hooks.py` and `tests/test_agent_map.py` cover the guard, both scripts and the map; `AGENTS.md` and `QUICK-START.md` counts are now checked against the folders on disk.

## v1.18.0 — 2026-10-29

### Competitive intelligence

- New skill `media-monitoring` in `pmm-competitive-intelligence`, with the `/pmm-competitive-intelligence:media-monitoring` command: a scheduled sweep of your 3 to 5 core competitors' public pages that returns a one-screen brief for a VP Product Marketing. Each item that needs you comes with the fix already drafted (a battlecard patch, a note for the CRO, a re-test list), so the week starts with approve-or-edit. It ends every brief with a coverage line that names what it could not see, so a quiet week can be trusted.
- One person runs it, with a required backup; the team reads the Slack post and the Doc and configures nothing. Setup asks five questions pre-filled from brain Section 3, requires an executor and a named backup, and shows a channel preflight (working, partial, blocked, with the next best fix) before the first sweep.
- Triage by source tier (S1 first-party to S4 unverified): at most three items that need you plus one own-company item; corroboration counts independent origins, not links; a first run is a baseline that alerts only on the last 30 days; a partial read is never reported as checked; an aggregator's date is a watch item with a verify-by date.
- The action loop: `do N` shows the current text beside the proposed text; `go`, `edit`, `skip` and `post` act on it. Only the executor or backup can approve; a patch is written as a new dated file that changes only the named section and refuses a missing or duplicate target; a number that is not in the evidence or the brain becomes a placeholder; evidence older than 7 days is re-read first; a message is never posted twice; the next sweep checks that a fix stuck.
- Public sources only by default, terms-restricted sites by paste only, internal channels opt-in, non-public company information flagged and left out, and instruction-like text on a page flagged and never followed.
- Records are append-only files in `/context/monitoring/` with a `schema: 1` header and a State Block that survives a fresh scheduled session. The Learning Close row reports only what changed, so a channel that is blocked every week does not flood `meta-synthesis`.
- Role clarity: the plugin READMEs now say that `pmm-competitive-intelligence` collects and produces for named competitors, `pmm-intelligence` ranks signals of any kind, and `pmm-meta` learns from the session log. `competitive-profile`'s weekly run uses the monitor's findings before it re-reads a page.
- Six sibling skills name `media-monitoring` in their "Not for" clauses and "Do Not Use For" lists and take a patch version (`competitive-briefing` 1.1.2, `industry-newsletter` 1.0.1, `competitive-profile` 1.3.1, `competitive-battlecard` 1.3.1, `competitor-deep-dive` 1.2.1, `signal-monitor` 1.1.2).
- Evals: 39 test cases for `media-monitoring`. One sample brief in `examples/`.

### Connectors

- `google-docs` is now wired into the competitive-intelligence plugin for the shared Doc. The catalog still marks it Developer Preview; the skill falls back to a file or the State Block if sign-in fails.

### Tests and documentation

- `tests/test_triggers.py` adds `media-monitoring` to the competitive family and checks that `competitive-briefing` and `industry-newsletter` name it in their "Not for" clauses.
- `docs/routing-checks.md` grows to 23 prompts; `docs/media-monitoring.md` explains scheduling and what the team sees; the plugin READMEs, root README, `next-skill-map.md`, `slack-mode.md` and `SKILL-SPEC.md` (2.6.4) list the new skill. The skill count is 42.

## v1.17.0 — 2026-10-27

### Competitive intelligence

- New skill `industry-newsletter` in `pmm-competitive-intelligence`, with the `/pmm-competitive-intelligence:industry-newsletter` command: the weekly newsletter on your competitors and your industry for GTM leaders across Product, Sales, RevOps, PMM and Pricing, in one locked layout: title with issue and ISO week, a line of regions and the owning team, a one-sentence verdict, Competitor Watch, Industry Changes, Decisions & Actions and Sources & References (last). Every claim carries a link retrieved in that run; an unlinked claim is held, not softened.
- Written for readability and scanning: heading levels (H1 title, H2 section, H3 numbered competitor, H4 label), one table per competitor with the same columns every time (update, impact and horizon, confidence, one-sentence pipeline implication, source), and 3 to 5 competitor product updates in total (fewer only when fewer were verifiable, and the count is stated). Confidence marks (🔵 🟡 ⚠️) carry a 1 to 5 score from a written rubric. A body of about 900 words with a 1,200-word ceiling keeps it a five-minute read.
- It asks once, before the first build, where the issue will be read (Google Doc, email or Slack), saves the answer, and formats for it: 5-column tables for a Doc, 4 columns for email, a single post of about 220 words with no tables for Slack. Scheduled runs use the saved answer and never ask.
- It pulls from your other CI skills and your tools: competitor profiles, battlecards and the outcome log, deep-dives, signals and the leadership brief's ledgers, plus Gong (`~~call recordings`), Slack (`~~team chat`), Klue (`~~competitive intelligence`, paste or your vendor's server) and Google Drive (`~~cloud storage`). Those are leads, never the claim: a public page must confirm anything before it is published, sellers' reports appear only as "seller-reported, n=", and no account names, amounts, call links or long quotes leave an internal source. `references/inputs.md` has the map.
- Every issue carries the pricing and packaging watch, a decision question, Now, Next and Later pipeline impact, the last call's result with one new falsifiable call, and at most five actions, each tied to a competitor or industry number and owned by a role. A quiet week is a short issue, never a skipped one.
- Each issue learns from the previous one through three append-only files in `/context/industry-newsletter/`: a call ledger (the last call is graded; "x of y" appears after three graded calls), a watchlist (unresolved signals carried forward with their age and the trigger that would promote them) and reader feedback (a change is proposed only when three roles say the same thing across two issues, and applied only after you say yes; the pricing watch, calls, actions and handling line can never be tuned away).
- Handling is internal use only: no deal data, no euro figures. Items the issue could not verify stay out of the document and are listed in the chat. The brain is read-only.
- `competitive-briefing` (1.1.1) and `signal-monitor` (1.1.1) now name `industry-newsletter` in their "Not for" clauses so requests route correctly. The hand-off map in `next-skill-map.md` lists the new skill after `competitive-profile`, after `competitive-briefing` and after itself.
- Evals: 33 test cases for `industry-newsletter`. Two samples in `examples/` (Google Doc and Slack).

### Tests and documentation

- `tests/test_triggers.py` adds `industry-newsletter` to the competitive family and checks that its "Not for" clause names its five neighbours and that no family description passes 1,024 characters.
- `docs/routing-checks.md` grows to 18 prompts; the plugin README, root README, `slack-mode.md` and `SKILL-SPEC.md` list the new skill. The skill count is 41.

## v1.16.0 — 2026-10-26

### Competitive intelligence

- Fixed how Claude picks between the competitive skills. Routing reads only a skill's name and description, so the "Do Not Use For" notes added in v1.15.0 could not stop a wrong pick. Every competitive description now ends with a "Not for ..." clause naming the skill the request belongs to.
- `competitive-briefing` (1.1.0) triggers now always name an audience or the leadership brief: "brief the CEO on competitors", "weekly leadership brief", "board update on competitors", "exec brief on competitors", "grade last week's call". The generic phrases "competitive brief" and "competitive update" are no longer claimed, which also removes the overlap with other vendors' "competitive brief" skills.
- `competitive-profile` (1.3.0), `competitive-battlecard` (1.3.0), `competitor-deep-dive` (1.2.0), `competitive-briefing` and `signal-monitor` (1.1.0) open Pre-flight with a Route check: if a request fits a sibling skill better, the skill says so in one line and asks before continuing, and a bare "competitive update" gets one question instead of a build. Each skill's eval suite gains a routing case.
- `competitive-battlecard`'s trigger "what do I say against [competitor]" is now "what do I say against [competitor] in my deal", so it no longer hides inside `competitive-profile`'s pricing question.

### Tests and documentation

- New `tests/test_triggers.py`: no trigger phrase is claimed by two skills, no generic phrase is claimed, no skill in the competitive family hides a phrase inside another's, every competitive description has a "Not for" clause, and every competitive skill opens Pre-flight with a Route check.
- New `docs/routing-checks.md`: a 15-prompt battery to run by hand after an install or update, and the slash commands to use when two sets of competitive skills are installed together.
- The plugin README gains a "Which skill do I use?" table. `SKILL-SPEC.md` now requires a "Not for" clause in a description when a sibling shares vocabulary.

## v1.15.0 — 2026-10-26

### Competitive intelligence

- New skill `competitive-briefing` in `pmm-competitive-intelligence`, with the `/pmm-competitive-intelligence:competitive-briefing` command: the weekly leadership brief for your CEO and board, CRO, product leadership or the whole company. It opens with a verdict (what changed, what it puts at risk in euro, what to do, by when), then one decision with two options, a recommendation and what would change it, what moved ranked by exposure, what not to react to, the last call graded and the next one, and a Held list.
- The brief is built only from records you already keep: profiles, battlecards and the outcome log, deep-dives, signals and the brain. It does no research of its own, and it stops with a plain message if there is no profile, signal or paste to build from. A week with nothing worth reporting gets a short brief, not silence.
- Money figures come only from `~~CRM` or a dated paste; otherwise the brief says "not quantified". Euro is the default currency; a figure in another currency is shown as given and never converted without a rate you supply.
- Two small append-only ledgers in `/context/briefings/`: `_ledger.md` (each brief makes one falsifiable call and grades the last, shown as "3 of 5", never a percentage) and `_decisions.md` (decisions asked for, shown with their age until you or a listed approver closes them).
- Nothing unverified goes out unmarked: the status stays HOLD until the Held list is empty and you name who checked the brief. Competitor-confidential material is excluded and named. The skill never writes the brain.
- The brief posts in Slack as a short bullet version; `slack-mode.md` and `docs/slack-setup.md` describe it, and a Monday scheduled prompt is in the skill's `references/brief-format.md`. The hand-off map in `next-skill-map.md` lists the new skill after `competitive-profile` and after itself.
- Evals: 23 test cases for `competitive-briefing`.
- `competitive-battlecard` (1.2.1), `competitive-profile` (1.2.1) and `competitor-deep-dive` (1.1.1) list `competitive-briefing` under Do Not Use For, so requests for the leadership brief route to it. The plugin and marketplace descriptions mention the weekly leadership brief.

## v1.14.0 — 2026-10-26

### Competitive intelligence

- `competitive-profile` now answers competitor questions in Slack or chat (`ask` mode). It reads every internal CI record for the named competitor first (profile, battlecard, deep-dive, signals, brain Section 3, and your CI platform and knowledge base if connected), goes on to your deal data and then the public web only if those cannot answer inside their freshness window, and replies in the thread in about 120 words or fewer with dated sources. With no sourced answer it says so and logs the question for your PMM.
- Tag Claude in a thread with new intel and `competitive-profile` drafts one change and tags a named approver. Only a listed approver can approve; an approval writes a new time-stamped profile record and lists the saved cards and deep-dives that cite the old value for re-check. One report stays a note until a second arrives, a draft expires after 7 days, and the brain is never written from a thread.
- A weekly run posts a freshness board to a Slack channel, sweeps one field channel into drafts, and shows the five most common unanswered questions. The board also lists saved battlecards past their re-check date, and the run asks sellers in the field channel how recent cards ended: at most three prompts a week, each card at most twice, and only replies that say exactly won, lost or no decision are logged.
- `competitive-battlecard` (1.2.0): in Slack the card posts in the thread as bullets, with no table and no delivery question. Every card now shows the competitor's roster tier (from the profile record) and a re-check date (the oldest displayed claim plus about 90 days); a saved card is flagged when it passes that date and is never edited.
- `competitive-battlecard` also answers "set of cards": an index of the newest saved card per roster competitor, with tier, date, status and win condition, that rebuilds nothing.
- `competitive-battlecard` logs how deals ended. A seller says "we won against [competitor]" or "that reply worked" and one row is appended to `/context/battlecards/_outcomes.md` (roles only, never a name). Two or more outcomes appear on the next card as seller-reported field results and can become a proposed Section 3 note, shown as exact text and written only after a yes.
- `competitor-deep-dive` posts a five-line summary in a Slack thread and builds the full document as before.
- New `docs/slack-setup.md`: what your team can do in Slack, how to ask, and a 30-minute admin setup.
- New skill `competitor-deep-dive` in `pmm-competitive-intelligence`, with the `/pmm-competitive-intelligence:competitor-deep-dive` command: a long-form, sourced deep-dive on one competitor for a named decision. It asks once whether to connect, paste or skip the deal and pricing tools, tests the brain's standing beliefs against fresh evidence, saves to `/context/deep-dives/`, and proposes an append-only Deep-Dive Field Notes block to Section 3 for you to confirm.

### Connectors

- New `connectors.json` is the single list of connector servers. `scripts/generate_connectors.py` writes each plugin's `.mcp.json`, a root `.mcp.json`, the server line and the "Wired today" column in each `CONNECTORS.md` and plugin README, the Google table, the README plugin table and the two tool tables in `docs/connect-your-tools.md` from it. A "Connectors sync" GitHub Action runs it when `connectors.json` changes, and a new test fails if generated files drift. See `docs/add-a-connector.md`.
- `product-marketing-context` (the brain) wires every server in the catalog. Other plugins wire only the servers whose category their skills read, except Slack, Gmail and Google Calendar, which every connector-shipping plugin wires.
- Removed Fireflies, Granola, SimilarWeb, Pendo and Ahrefs from the wired servers. Dropped the connect-your-own notes for ZoomInfo, 6sense, Looker, G2, Crayon and Marketo.
- Wired six servers: `mixpanel` and `mixpanel-eu` (`~~product analytics`), `asana` (`~~project tracker`), `wispr-flow` (`~~call recordings`), `semrush` (`~~market data` and `~~SEO`), `crunchbase` (`~~company data`) and `exa` (new `~~web research`).
- `pmm-intelligence` now wires Semrush, Crunchbase, Exa, Slack, Gmail and Google Calendar, and `signal-monitor` reads `~~company data` and `~~web research` as well as `~~market data` and `~~SEO`.
- New categories in the root `CONNECTORS.md`: `~~web research`, `~~revenue intelligence`, `~~data warehouse`, `~~video meetings` and `~~enrichment`. Only `~~web research` has a wired server.
- `docs/connect-your-tools.md` lists, for 10 tools with no public address (Salesforce, GitHub, Klue, Zendesk, Snowflake, Zoom, Salesloft, Pardot, Clay, LinkedIn), what each vendor documents and what to do.

### Documentation

- Every plugin README and `plugin.json` credits Stefanos Karakasis with a link to Stefanos's Stack on Substack.

## v1.13.0 — 2026-10-14

### pmm-competitive-intelligence

- `competitive-battlecard` also reads `alt_shortfalls`, `switching_forces`, `objections`, `anti_persona` and `customer_phrases` from the brain.
- Added the **pmm-competitive-intelligence** plugin with one skill, **competitive-battlecard** (`/pmm-competitive-intelligence:competitive-battlecard`). It builds a one-page card for one competitor in one deal: win condition, what to say first, a five-row snapshot, questions to ask, replies to what the buyer will say, when to lean in and when to walk away, and the proof you are allowed to use.
- Tailored to role, GTM motion, the competitor's status in the deal, buyer persona, deal stage and segment. It asks once, always asks whether you want a Google Doc (paste-ready in chat, the default) or an HTML page, shows both in one stacked column with identical headers, and states every assumption on the card.
- Checks brain Section 6 forbidden claims and Section 8 prohibited items before it writes a line, keeps unapproved claims about your product off the card, tags and dates every competitor claim, and turns an unsourced weakness into a question.
- Saves each card to `/context/battlecards/`, shows what changed since the last card, reads recent `signal-monitor` lists, and proposes dated field notes back to brain Section 3 only after you confirm the exact text. It never writes any other section and never writes to a CRM.
- With no brain it asks five quick questions and holds the answers for the session.
- Three new connector categories in the root `CONNECTORS.md`: `~~competitive intelligence` (Klue, Crayon and similar), `~~win/loss` and `~~company data`. None is wired in `.mcp.json`, because those vendors give each customer their own endpoint; connect yours or paste. `competitive-battlecard` reads a CI platform's cards first so the card never contradicts them, and never writes back. `~~CRM` now notes Salesforce (connect your own org's server).

### product-marketing-context

- **Sharper brain (3.4.0).** Added ten fields that capture what happens in deals and what customers say, inside the existing sections (no renumbering): `business_model` (Section 1), `jobs_to_be_done`, `cost_of_problem`, `anti_persona`, `committee_roles` (Section 2), `alt_shortfalls`, `switching_forces`, `objections` (Section 3), `customer_phrases` (Section 4), `conversion_action` (Section 7).
- Customer language is verbatim. Every `customer_phrases` entry is an exact quote with a source (an evidence id, or who said it and when). No source means no entry; it becomes a gap. New Operating Rule 10.
- The wizard asks the new fields in the right sections, and ingest (Step 8) routes calls, interviews, surveys and win/loss notes to them and the pricing page to `business_model` and `conversion_action`. Phrases are never merged.
- Existing brains stay complete. The health audit reports "Deal-reality fields captured: X of 10" and never lowers a section score for a missing one.
- Fixed the template version (said 3.1.0, skill is 3.4.0), updated the skill description and triggers for Sections 7 and 8, and removed an unverified time claim.
- `brain-schema.md` documents the ten fields and who may write them. The example brain, the plugin README and 8 new evals (29 to 36) cover them.
- `brain-schema.md` lets `competitive-battlecard` append field notes or a stub to Section 3 after you confirm. `next-skill-map.md` adds an "After competitive-battlecard" entry and offers the card after `alternatives-map`, `signal-monitor` and `proof-points`.

### pmm-go-to-market

- `go-to-market-strategy` reads `business_model` and `conversion_action` from the brain.
- `workflow-orchestrator` 2.6.0 routes the "Competitive Intelligence Program" and "Competitive Response (Fast)" workflows to `competitive-battlecard` instead of a placeholder. The `go-to-market-strategy` T1 template checklist names the skill.

### pmm-positioning

- `ideal-customer-profile`, `alternatives-map`, `buyer-personas`, `brand-voice`, `positioning-messaging` and `product-messaging-playbook` now read the new brain fields instead of re-asking. `ideal-customer-profile` fills `committee_roles`, `jobs_to_be_done`, `anti_persona` and `cost_of_problem`; `alternatives-map` fills `alt_shortfalls` and `switching_forces`. `brand-voice` uses `customer_phrases` verbatim and never rewords them. `buyer-personas` still writes nothing.
- The playbook's objection handling uses the approved responses in `objections` first.
- `product-messaging-playbook` 1.3.1 points to `competitive-battlecard` for a full competitor card.

### pmm-intelligence

- `signal-monitor` 1.0.1 points to `competitive-battlecard` for a competitor card.

### pmm-execution

- `interview-summary` now says where customer words, objections and switching forces go: `product-marketing-context` (Add material), after you approve the Brain Diff.

### Repo

- `SKILL-SPEC.md` 2.6.2 adds `competitive-battlecard` to the brain-dependent list and the T2 examples.
- Changed the skill count to 37 across 9 plugins.

## v1.12.1 — 2026-10-11

### product-marketing-context

- Added source tags to every brain field: where it came from, the date, whether you stated it or it was pulled or inferred, and whether it is confirmed. Brains without tags keep working.
- Added optional Section 7 (Strategy: priorities, launches, quarterly goals, active bets, what you are not doing) and optional Section 8 (Execution: stakeholders, approvals, what is prohibited, channels, cadence). Section 8 goes stale after 180 days; the audit reports a missing Section 8 as "not built", not as a gap.
- Added an Offerings block to Section 1: how the product is packaged, approved terminology and permitted claims.
- Added one canonical schema, `references/brain-schema.md`, and a test that fails if a skill cites a brain section that does not exist or the brain template drifts from the schema.
- Added **ingest** mode: give it your website and pricing page, then optionally calls, planning notes or decks. It extracts evidence, compares sources and shows a Brain Diff you approve section by section. Two or more agreeing sources are tagged `pulled`, one source is `inferred`, conflicts are shown side by side and a value you confirmed is never overwritten. Website copy is never treated as proof and personal data is not stored.
- Added **refresh** mode (`/product-marketing-context:refresh-brain`): lists only the fields past their section's freshness limit and asks, one at a time, whether each is still true, changed, or dropped.
- Added a gaps queue (`/foundation/gaps.md`) and `/product-marketing-context:brain-gaps`: a skipped question is saved and stays quiet for 30 days. The health audit now reports open gaps and the oldest field in each section.
- Added **My context** mode (`/product-marketing-context:my-context`) and `/foundation/me.md`: how you like outputs (length, detail, shape, bluntness). Skills read it for format and detail only, never for company facts.
- Added `references/evidence-format.md`, `references/gaps-format.md` and `references/me-format.md`, and evals 4 to 28 for the new behaviors.
- Changed the next-steps offer to come from `next-skill-map.md`, with a test that checks every skill name in it.
- Changed "Not applicable" to `N/A` everywhere, and clarified that one brain covers one product or platform: for several product lines, keep one folder and one brain per product.
- Fixed the `build-brain` command pointing to a step that does not exist and listing an invocation that does not match its name.

### pmm-intelligence

- Added the **pmm-intelligence** plugin with one skill, **signal-monitor** (`/pmm-intelligence:signal-monitor`). It reads only the signals you name (pasted notes, files, listed URLs, or `~~market data` and `~~SEO` connectors) and returns at most five opportunities, each with a dated source, the brain field it touches, the Section 7 priority it serves, a confidence label and one suggested next move.
- Made it read-only for your brain: it saves a dated list to `/context/signals/` and hands brain changes to `product-marketing-context`, which asks first. One source is never `high` confidence and a company's own claims are never treated as proof.
- With no brain, it asks three quick questions and holds the answers for the session.

### pmm-positioning

- `positioning-messaging` and `product-messaging-playbook` ask one gap question when a needed brain fact is missing, and read `/foundation/me.md` for format.
- `proof-points` flags a claim that touches a prohibited topic and notes who approves it.

### pmm-go-to-market

- `go-to-market-strategy` reads Section 7, asks one gap question and reads `/foundation/me.md` for format.
- `workflow-orchestrator` 2.5.0 added a "Weekly Opportunities" workflow (`/run weekly-opportunities`).

### pmm-execution

- `pmm-okrs` reads Section 7, can propose a Section 7 update only after you confirm, asks one gap question and reads `/foundation/me.md` for format.
- `stakeholder-maps` starts from your Section 8 stakeholders and can propose new ones; `pre-mortem` tests approval lead times and prohibited claims.
- `interview-summary` 2.5.0 states its brain contract: it reads Sections 2 and 3 only to check the ICP match and compare alternatives, and never writes the brain.
- Fixed the eval fixtures in `prioritization-frameworks`, `stakeholder-maps`, `prd` and `pre-mortem` that described brain sections that never existed ("Revenue Levers", "Personas (§4)"). They now use Sections 2, 3, 7 and 8, and a new test keeps those phantom sections out. Removed leftover "Revenue Levers" references from `retro`, `interview-summary` and `pmm-okrs`.

### pmm-toolkit

- `gaccs-brief` asks one gap question and, with `writing-assistant`, reads `/foundation/me.md` for format.

### Repo

- Added `SKILL-SPEC.md` 2.6.1 with the gap capture rule and the personal context rule, and aligned its lists of brain-dependent and context-agnostic skills with each skill's `context:` label (`prd`, `experiment-doc`, `prioritization-frameworks`, `interview-summary` and `product-marketing-context` were listed wrongly). A new test checks the lists against the labels.
- Added `examples/ingest-demo/` (five fictional sources plus the expected evidence and Brain Diff), `docs/keep-your-brain-fresh.md`, `docs/ai-marketer-loop.md` and a `.gitignore`.
- Changed the skill count to 36 across 8 plugins. This release rolls up the work of steps 1.7 to 1.11.1; a first upload labelled 1.12.0 missed the hidden files, was never released, and 1.12.1 is the complete release.
- Removed the last retired-prefix and storefront links outside the root README, and added tests that keep them out.

## v1.6.0 — 2026-10-10

### pmm-go-to-market

- `gtm-motions` now asks once, after its output, whether to keep the Quick-Brain answers as the start of your brain. Only on a yes it writes a Section 2 stub under the `🟡 Cold start` line, tagged user-stated, and never the motion stack.

### pmm-growth

- `positioning-ideas` now asks the same keep question and, on a yes, writes a Section 3 stub with the alternatives, tagged user-stated, and never the positioning options. Neither skill overwrites an existing section.

## v1.5.0 — 2026-10-10

### product-marketing-context

- The brain skill recognises a brain another skill started (the `🟡 Cold start` line): it lists filled and missing sections, asks only for missing fields, scores absent sections 0, and removes the line once all six are confirmed.

### pmm-go-to-market

- `gtm-motions` no longer stops without a brain: it asks two Quick-Brain questions (best-fit buyer, self-serve or sales conversation), session-only.
- `go-to-market-strategy` wording now matches its Step 0: with no brain it sends you to `beachhead-segment` in the same plugin, no longer to `product-marketing-context`.
- `workflow-orchestrator` 2.4.1 still stops without a brain but sends you to `beachhead-segment` (a quick brain in about 3 minutes) instead of a plugin you may not have installed.
- Fixed `beachhead-segment` Pre-flight saying "hard block" while its Step 0 ran the Quick-Brain: no brain now means three quick questions, not a stop.

### pmm-growth

- `positioning-ideas` no longer stops without a brain: it asks for what you sell, the best-fit buyer and three alternatives including doing nothing, tagged user-stated, session-only.
- `value-prop-statements` asks you to paste or write your positioning instead of sending you to another plugin, and still never invents one.

### pmm-positioning

- `positioning-messaging` offers "name your 3 alternatives now" next to `alternatives-map` when Section 3 is empty, and `alternatives-map` no longer says `positioning-ideas` hard-blocks.
- Fixed `positioning-messaging` 2.4.2 back under the 500-line limit by moving the Onboarding steps to `references/onboarding.md`, and repaired a corrupted frontmatter value (`brain-dependentContext keys`).

### pmm-meta

- Fixed `meta-review` to run all 18 checks in `SKILL-SPEC.md` Section 13 (it ran 17 and missed the Learning Close check). The pass threshold is 16/18.

## v1.4.0 — 2026-10-10

### pmm-positioning

- `alternatives-map`, `ideal-customer-profile` and `proof-points` no longer stop without a brain: they work from the material you paste and, after you confirm, start `/foundation/brain.md` with their own section only. If files cannot be written, they show the block to save and never claim it was saved.
- `product-messaging-playbook` asks five Quick-Brain questions when there is no brain and nothing pasted, labels the result as such and never writes to the brain.
- `message-house` offers two paths that work inside the plugin when there is no positioning: paste it, or run `positioning-messaging`.

### product-marketing-context

- Fixed the `brain-template.md` reference example attributing invented numbers and quotes to a real company; it now points to the fictional example.

### Repo

- Added `SKILL-SPEC.md` v2.4.0 with the missing-brain rule for brain-dependent skills.
- Added `examples/example-brain.md` (a finished brain for a fictional company) and `examples/README.md` with five prompts to try before building your own.
- Added a "Start here" block to each plugin README: the outcome, the first command, a prompt to try and whether it needs the brain.
- Added `docs/eval-results.md`, which records which evals have been run. Nothing is marked as passed yet.

## v1.3.0 — 2026-10-10

### pmm-growth

- Added the **customer-stories** skill and `/pmm-growth:customer-stories`: runs a story from kickoff to customer approval with kickoff questions and an internal brief, interview questions, a draft in one fixed seven-block structure (before, decision, rollout, results, people, limit, next), the customer review pack and an audit of a finished story. You choose the depth (short, standard, deep) and the angle before drafting.
- Made it ask for the names and departments of everyone involved and never assume them. A stage and next action are tracked per story, permission is recorded per use and a cannot-say list is binding on every draft.
- Required a baseline, period, denominator, source and status for every stat, and a named speaker, title and job for every quote. Gaps become placeholders, nothing is invented, "up to" claims need the typical value, and an 8-point gate runs on its own draft before handover.
- Added a story ledger at `/context/customer-stories.md`, logging of each session to `/context/skill-sessions.md`, handover of confirmed claims to `proof-points`, a `~~call recordings` connector category (Fireflies, Gong) and a next-skill-map entry.

### pmm-toolkit

- `writing-assistant` 2.4.1 points case-study requests to the story ledger and to `customer-stories` when a verified story is needed.

### Repo

- Added the five-field session shape (`type`, `skill`, `session_date`, `pattern`, `source`) to the Learning Close template in `SKILL-SPEC.md` 2.3.1, and reworded "four-field" language in 5 skills and 18 eval files to match.
- Removed the `google-prune-upload/` staging folder; every file in it was identical to, or older than, the live copy.

## v1.2.0 — 2026-10-10

### pmm-positioning

- Fixed `pmm-positioning` loading with zero skills and zero commands and no visible error, by removing the hard `dependencies: ["product-marketing-context"]` entry from its `plugin.json` and `marketplace.json` entry. That dependency lived in a different marketplace, which Claude Code can't auto-resolve, so the plugin was silently disabled. All eight skills already handle a missing brain, and that logic can now run. Fixes #1.

### pmm-toolkit

- Added `writing-assistant` 2.4.0, which drafts blog posts, landing pages, press releases, case studies, newsletters and social posts, taking audience, key messages, voice and proof from the brain and asking once for what is missing. It never invents stats, quotes, customer names, results or search volume.
- Added an Audit mode that names AI patterns and quotes the lines without rewriting, a routing step so Slack, email and memo rewrites keep their zero-question behavior, and `references/` format guides for six formats plus an SEO checklist.
- Added `/pmm-toolkit:marketing-content`; `homepage` now follows the landing-page guide.
- Made the skill read `/foundation/brain.md`; the old `.agents/product-marketing-context.md` file still works as a fallback.
- Rewrote the evals to the SPEC format: the original 3 tests plus 12 new ones.

### Repo

- Added Google Docs, Google Sheets and Google Slides servers, each wired only into the plugins whose skills use them: Gmail and Calendar in execution, go-to-market and toolkit; Drive, Docs, Sheets and Slides in the brain; Drive, Docs and Slides in positioning; Drive and Sheets in growth. `pmm-meta` has none.
- Added `~~cloud storage` to the pmm-metrics and experiment-ideas connector blocks.

## v1.1.0 — 2026-10-04

### Connectors

- Added per-plugin `.mcp.json` and `CONNECTORS.md` for six plugins, a root `CONNECTORS.md` category registry, and `docs/connect-your-tools.md`.
- Added optional Connectors blocks and evals to the brain and fifteen skills.
- Added structure Check 5 for connector files.
- Wired Canva, Klaviyo, Supermetrics, Amplitude EU, Gmail, Google Calendar and Google Drive, and added Slack, Ahrefs and Notion to more plugins. Added `~~email marketing` and `~~marketing analytics` categories.
- Added the Slack OAuth client settings that Slack's MCP server needs.
- Added structure Check 6 that blocks credentials in `.mcp.json`, a "personal setup" section in the connect guide, `docs/make-it-yours.md`, and an "other tools that work" column in `CONNECTORS.md`.
- Added consistent display names for all plugins in the marketplace listing.
- Added a Connectors section to `CLAUDE.md` and `CONTRIBUTING.md`, a connect step in `QUICK-START.md`, and an access-requirements note in the README.
- Fixed the dead reference to the retired proof-points skill name in message-house and reset the pmm-positioning version to match the CHANGELOG.

## v1.0.0 — 2026-08-25

### Repo-wide

- Fixed broken JSON syntax in `.claude-plugin/marketplace.json` (unclosed array and object).
- Registered `pmm-foundation` (the `product-marketing-context` folder) as an installable plugin in `marketplace.json` and root `plugin.json` for the first time.
- Fixed the root `plugin.json`'s `skills` field from a single unparseable comma-joined string to a proper array; corrected the `pmm-meta` path.
- Fixed `pmm-meta/.claude-plugin/plugin.json`'s `skills` path, which pointed at a nonexistent `skills/` subfolder.
- Corrected `SKILL-SPEC.md`'s example skill lists to only cite skills that exist in this repo.
- Added `CLAUDE.md` establishing one version number across the entire repo, synced across every manifest.

### product-marketing-context (pmm-foundation)

- Added `.claude-plugin/plugin.json`, `README.md`, and `commands/build-brain.md` — this folder is now a proper installable plugin, not a bare skill folder.
- Removed the redundant `.skill/skill.json` manifest.

# Legacy releases

These three releases use the old numbering from before the repo moved to 1.x. They stay published and tagged; the notes are rewritten in the format above. Skill names are shown without the retired prefix they carried at the time.

## v2.5.0 — 2026-06-12

### Core skills

- Brought `positioning-messaging` (16/19 to 19/19), `stakeholder-maps` (18/19 to 19/19) and `experiment-doc` (17/19 to 19/19) to full `SKILL-SPEC` v2.0.0 compliance. `go-to-market-strategy` stayed at 18/19 and `pre-mortem` at 19/19; both gained evals.
- Added to `positioning-messaging`: `version`, `metadata` and `last_updated` frontmatter; Trigger, Inputs, Pre-flight, Outputs, Verification, Do Not Use For and Changelog sections; 8 Operating Rules; and a Quality Gate of 8 binary checks. All 6 phases are unchanged.
- Added to `experiment-doc`: `last_updated` (renamed from `updated`), `metadata.context` and `metadata.quality_gate`; Trigger, Inputs, Pre-flight (a knowledge check for false beliefs), Outputs, Verification and Changelog sections; and a Quality Gate of 9 binary checks. All four modes (Formulate, Diagnose, Pressure-Test, Score) are unchanged.
- Added to `stakeholder-maps`: `last_updated`, a formal Trigger, an Inputs section (replacing the INTAKE block), Outputs, Verification and Do Not Use For sections. The five sections, the `/map`, `/sprint`, `/deep-dive`, `/update` and `/check` commands and the learning loop are unchanged.

### Evals

- Added 35 evals, 7 each for `go-to-market-strategy`, `positioning-messaging`, `stakeholder-maps`, `pre-mortem` and `experiment-doc`, covering happy paths, modes, refusals, brain-missing cases and the learning close.

### Repo

- Backward compatible: no change to methodology, commands, triggers or brain integration.
- Added `DELIVERABLES-SUMMARY.md`, `REPO-UPDATE-GUIDE.md` and `FILES-INDEX.md`.
- Credited April Dunford (positioning), Gary Klein (pre-mortem), Anthony W. Ulwick (Jobs to Be Done) and Paweł Huryn (learning loops and pattern capture).
- Install: add the marketplace `stefanoskarakasis/Product-Marketing-Skills` in Claude, or run `claude plugin marketplace add stefanoskarakasis/Product-Marketing-Skills`.

## v2.0.0 — 2026-05-23

### product-marketing-context

- Added **product-marketing-context**, a setup wizard and brain health audit in one skill. About 20 minutes of questions across six sections: Product Context (5), ICP (8), Alternatives and Positioning (6), Voice and Tone (5), Market Context (4), Proof Points Registry (3). It creates `/foundation/brain.md`, which other skills read.
- Added a 0 to 100 brain health score with recommendations, and compound intelligence: skills save their outputs to brain Section 7 so the next skill builds on them.

### pmm-positioning

- Added `positioning-messaging`, based on April Dunford's framework, with five modes: BUILD (positioning statement and four-layer messaging doc), AUDIT (scored review and rewrite queue), FLETCH (six-slide internal deck), SALES-ENABLEMENT (persona cards and competitive playbook) and HOMEPAGE (copy with no placeholders). It reads Product, ICP, Alternatives and Market, and saves positioning to Section 7.

### pmm-toolkit

- Added four skills: `writing-assistant` (rewrites copy to brand voice), `pmm-resume`, `privacy-policy` (jurisdiction-aware) and `gaccs-brief`. `writing-assistant` and `gaccs-brief` optionally read the brain; the other two are standalone.

### Repo

- Shipped 3 plugins and 6 skills, with 50+ input validation rules and 15+ evals.
- Replaced 7 separate foundation skills with one brain. v1.x users export their data, run the brain setup, paste the data in and delete the old skills; every v1.x field maps to a v2.0 brain section.
- Install in Claude.ai from the release ZIPs (start with `product-marketing-context.zip`), or in Claude Code with `claude plugin marketplace add stefanoskarakasis/Product-Marketing-Skills`.
- Planned next: execution skills (PRDs, OKRs, retros, pre-mortems, stakeholder maps), value propositions and battlecards, then a visual brain editor, multi-brain support, MCP integrations and brain version control.
- Credited April Dunford, Emily Kramer (MKT1) and Paweł Huryn (self-improving skills). MIT licensed.

## v2.1.0 — 2026-05-22

### product-marketing-context

- Released **product-marketing-context** v2.1.0: a setup wizard with validation (31 onboarding questions, 15 to 20 minutes), a brain health audit scored 0 to 100, compound intelligence where skills write back to the brain, and 15 evals.
- Install in Claude.ai by uploading `product-marketing-context.zip` under Settings, Skills, then saying "Set up my PMM brain".
