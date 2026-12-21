# Product Marketing Skills for AI Agents

**A collection of Product Marketing skills for Claude and other AI agents.** Positioning, competitive intelligence, sales enablement and go-to-market planning for B2B SaaS PMMs and GTM operators. Built on the [Agent Skills spec](https://agentskills.io/specification.md).

**How it works:** you build a short company "brain" once, a file with your product, buyers, competitors and proof. It takes about 15 minutes. Every skill reads it before it writes, so you stop re-explaining your company in each chat. Your brain changes only with your yes.

**What it touches:** the files you give it, and any tools you choose to connect. Connecting tools is optional.

**Start here:** [pick a skill by job](docs/pick-by-job.md), or go to the [Quick start](#quick-start).

Install paths are tested on Claude Code and Codex. The written evals for the skills' output have not been run yet: see [eval results](docs/eval-results.md).

Built by [Stefanos Karakasis](https://stefanoskarakasis.substack.com/). Subscribe to [Stefanos's Stack](https://stefanoskarakasis.substack.com/) for more.

New to the terminal? Follow the [step-by-step guide](docs/QUICK-START.md).

Want your skills to read your CRM, calls, email and Slack? Follow the [connectors guide](docs/connect-your-tools.md). Skills are written to ask before writing to a tool; see [what connectors can do](#connectors-optional).

**Contributions welcome!** Improved a skill or built a new one? [Open a PR](#contributing).

Run into a problem or have a question? [Open an issue](https://github.com/stefanoskarakasis/Product-Marketing-Skills/issues).

## Contents

- [Why a brain?](#why-a-brain)
- [Rules every skill follows](#rules-every-skill-follows)
- [Quick start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
- [Commands](#commands)
- [All 54 skills](#available-skills)
- [Connectors](#connectors-optional)
- [Contributing](#contributing)
- [Author](#author)
- [Try the example](docs/examples/)

---

## Why a brain?

Every new chat starts from zero. You paste the ICP. You re-explain the competitors. You fix the tone. Again.

`product-marketing-context` ends that. It builds one document, `/foundation/brain.md`, in about 15 minutes, and every other skill reads it before it writes a word.

| Without a brain | With the brain |
|---|---|
| Every chat starts from zero | Every skill starts from your company |
| You re-paste the ICP and the competitors | The skill reads them from the brain |
| Your best prompt lives in one person's chat | Your best work lives in one file the whole stack reads |
| Output sounds like any B2B SaaS company | Output sounds like yours |

| The brain holds | |
|---|---|
| **Your company** | Product, ICP, alternatives |
| **How you sound** | Positioning, voice |
| **What you can claim** | Market context, proof points |

---

## Rules every skill follows

- **No invented facts.** No source means unverified, or a question.
- **Your brain changes only with your yes.** You see the exact before and after first.
- **Connectors are optional.** Paste your notes and start.
- **Skills are written to ask before writing to your tools.** That is an instruction in each skill, not a lock. In Claude Code, the competitive plugin adds a guard that stops a connector from sending or posting until you approve it.
- **Many skills keep a one-line session log in your own files.** At the end of a session they add a line to `/context/skill-sessions.md` in your project, noting what the session taught. Some do this without asking. It stays in your files and this repo never sends it anywhere. You can read it, edit it or delete it.

---

## Quick start

**Before you start:** have an AI coding agent installed and signed in. Claude Code is the best-tested path.

Install every skill:

```bash
npx skills add stefanoskarakasis/Product-Marketing-Skills -a claude-code
```

Install only some:

```bash
npx skills add stefanoskarakasis/Product-Marketing-Skills --skill product-marketing-context message-house
```

Then say this in your agent:

```text
Build my brain from our website and pricing page.
```

Once the brain exists, try `Map our alternatives from these win/loss notes: [paste]` or `Build me a battlecard against Acme`.

### Works with any AI coding agent

The skills are plain markdown folders, each with a `SKILL.md`, so any agent that reads markdown instructions can use them.

| Agent | Where the skills go | Status |
|---|---|---|
| Claude Code | `.claude/skills/` in a project, or `~/.claude/skills/` for you | Tested |
| Codex | `.agents/skills/` in a project, or `~/.agents/skills/` for you | Tested |
| Cursor | `.cursor/skills/` or `.agents/skills/`. It also reads `.claude/skills/` | Folders as documented by Cursor |
| Gemini CLI, Grok CLI, Windsurf | Paste the `SKILL.md` you need into the tool's custom instructions or rules | Not tested here |
| Any other agent | Point it at the `SKILL.md` file, or paste it | Not tested here |

Slash commands come only with the Claude Code plugin ([option 2](#option-2-claude-code-plugin)). The full copy commands are in [option 4](#option-4-clone-and-copy).

---

## Installation

Not sure? Use option 1 for skills only, or option 2 if you also want slash commands and connectors.

| Pick your path | Best for | What you get |
|---|---|---|
| **[1. CLI](#option-1-cli-install-recommended)** (recommended) | The fastest start, with any agent | **Skills** |
| **[2. Claude Code plugin](#option-2-claude-code-plugin)** | Slash commands and your tools | **Skills + commands + connectors** |
| **[3. Codex plugin](#option-3-openai-codex-plugin)** | Codex users | **Skills + connectors** |
| **[4. Clone and copy](#option-4-clone-and-copy)** | Choosing files by hand | **Skills** |
| **[5. Git submodule](#option-5-git-submodule)** | A team repo with one pinned version | **Skills** |
| **[6. Fork](#option-6-fork-and-customize)** | Making your own version | **Everything** |

### Option 1: CLI Install (Recommended)

**One command.** Uses [npx skills](https://github.com/vercel-labs/skills).

```bash
npx skills add stefanoskarakasis/Product-Marketing-Skills
```

Pick your agent when asked, and select all skills for the full set.

> **Asking your agent to run it for you?** Add `-a claude-code`, or the skills may land where Claude Code does not look.

<details>
<summary><b>Install only some skills, or see the list first</b></summary>

Only some skills:

```bash
npx skills add stefanoskarakasis/Product-Marketing-Skills --skill product-marketing-context message-house
```

See what is available:

```bash
npx skills add stefanoskarakasis/Product-Marketing-Skills --list
```

</details>

### Option 2: Claude Code Plugin

Paste these into your **terminal**, not into the Claude chat.

#### Step 1: Add the marketplace

```bash
claude plugin marketplace add stefanoskarakasis/Product-Marketing-Skills
```

#### Step 2: Install the brain

```bash
claude plugin install product-marketing-context@pmm-skills
```

This also adds the brain's connector list: 32 optional servers. None is used until you sign in to it. See [what connectors can do](#connectors-optional).

#### Step 3: Add what your job needs

**Competitive intelligence** (battlecards, competitor tracking, leadership briefs)

```bash
claude plugin install pmm-competitive-intelligence@pmm-skills
```

**Sales enablement** (discovery calls, objections, deal reviews, sales assets)

```bash
claude plugin install pmm-sales@pmm-skills
```

**Positioning and messaging** (ICP, alternatives, personas, proof points)

```bash
claude plugin install pmm-positioning@pmm-skills
```

**Go-to-market** (first segment, launch plan, GTM motion)

```bash
claude plugin install pmm-go-to-market@pmm-skills
```

<details>
<summary><b>More to add:</b> planning, growth, writing, weekly signals, skill building</summary>

```bash
claude plugin install pmm-execution@pmm-skills
claude plugin install pmm-growth@pmm-skills
claude plugin install pmm-toolkit@pmm-skills
claude plugin install pmm-intelligence@pmm-skills
claude plugin install pmm-meta@pmm-skills
```

</details>

**What you get:** skills that run when you ask in plain words, slash commands such as `/pmm-sales:prep-discovery`, and the connectors each plugin uses. Only the competitive plugin adds a guard that stops a connector from sending or posting until you approve it. In the other plugins the skills ask first, but nothing enforces it.

<details>
<summary><b>Already inside Claude Code?</b> Use the slash commands, one line at a time</summary>

```bash
/plugin marketplace add stefanoskarakasis/Product-Marketing-Skills
```

```bash
/plugin install product-marketing-context@pmm-skills
```

For any other plugin, change the name before `@pmm-skills`.

</details>

<details>
<summary><b>How connectors load</b></summary>

- `product-marketing-context` (the brain) wires the whole catalog, so installing it alone gives you every connector.
- Each other plugin wires only what its skills read.
- If you instead load the repo root as one plugin, the root `.mcp.json` carries the same catalog. Pick one path: using both declares the same servers twice.

</details>

<details>
<summary><b>A skill stopped running when you ask in plain words?</b></summary>

Claude Code gives the skill list a limited share of memory. With many plugins, or a model with a smaller memory, it drops descriptions. Install fewer plugins, or add this to `~/.claude/settings.json`. It uses more memory on every message.

```json
{ "skillListingBudgetFraction": 0.05 }
```

</details>

### Option 3: OpenAI Codex Plugin

Paste these into your **terminal**.

#### Step 1: Add the marketplace

```bash
codex plugin marketplace add stefanoskarakasis/Product-Marketing-Skills
```

#### Step 2: Install the brain

```bash
codex plugin add product-marketing-context@pmm-skills
```

#### Step 3: Add what your job needs

Use any plugin name from Option 2. For example:

```bash
codex plugin add pmm-sales@pmm-skills
```

**What you get:** the skills of each plugin you add, plus its connectors (sign in before first use). Ask in plain words.

To pick up new releases later, run `codex plugin marketplace upgrade`.

### Option 4: Clone and Copy

<details>
<summary><b>Show the copy commands</b></summary>

Each agent reads skills from its own folder. Copy the skill folders there.

| Agent | Project folder | Personal folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |

```bash
git clone https://github.com/stefanoskarakasis/Product-Marketing-Skills.git
mkdir -p .claude/skills
cp -r Product-Marketing-Skills/product-marketing-context .claude/skills/
cp -r Product-Marketing-Skills/pmm-*/skills/* .claude/skills/
```

For Codex, replace `.claude/skills` with `.agents/skills`. The brain is copied whole because its helper scripts live inside it. Folders are as documented by [Claude Code](https://code.claude.com/docs/en/skills) and Codex at the time of writing.

**Cursor:** the skills are plain `SKILL.md` folders, so the copy method works there too (Cursor documents `.cursor/skills/` and `.agents/skills/`, and also reads `.claude/skills/`). The repo also ships Cursor plugin manifests (`.cursor-plugin/`); they pass the JSON schemas in Cursor's public `cursor/plugins` repo, but they have not been tested inside Cursor itself. Connectors: Cursor reads `mcp.json`, not the `.mcp.json` files shipped here, so add your connector in Cursor's own MCP settings.

</details>

### Option 5: Git Submodule

<details>
<summary><b>Show the submodule commands</b></summary>

Run these inside your own git project:

```bash
git submodule add https://github.com/stefanoskarakasis/Product-Marketing-Skills.git .agents/pmm-skills
mkdir -p .claude/skills
cp -r .agents/pmm-skills/product-marketing-context .claude/skills/
cp -r .agents/pmm-skills/pmm-*/skills/* .claude/skills/
```

For Codex, replace `.claude/skills` with `.agents/skills`. To update, run `git submodule update --remote`, then run the two copy lines again.

</details>

### Option 6: Fork and Customize

1. Fork this repository
2. Customize skills for your specific PMM needs
3. Clone your fork into your projects

> [!IMPORTANT]
> **Installed? Build your brain next.** Say this:
>
> ```text
> Build my brain from our website and pricing page.
> ```
>
> It takes about 15 minutes and writes `/foundation/brain.md`. Every skill reads it first, and nothing in it changes without your yes. One brain covers one product ([how it loads](docs/agents-map.md)).
>
> **Then try a battlecard or a call plan:** "Build me a battlecard against Acme" or "Prep my discovery call with the VP Finance at Tidewell Foods".

---

## How it fits together

```
                  product-marketing-context
                  /foundation/brain.md  (built once)
                            |
        every skill below reads it before it writes
                            |
  +--------------+--------------+--------------+--------------+
  | positioning  | go-to-market | competitive  | execution    |
  | ICP, message | beachhead,   | profiles,    | OKRs, PRDs,  |
  | house, voice | launch tier  | battlecards  | retros       |
  +--------------+--------------+--------------+--------------+
        growth | intelligence | toolkit | meta  (same pattern)
```

## Usage

Ask in plain words. The right skill picks itself.

| Say this | Skill that runs |
|---|---|
| "Build my brain from our website and pricing page" | `product-marketing-context` |
| "Build my ICP from these customer interviews" | `ideal-customer-profile` |
| "Write positioning for our new product" | `positioning-messaging` |
| "Build me a battlecard against Acme" | `competitive-battlecard` |
| "Prep my discovery call with the VP Finance at Tidewell Foods" | `discovery-call-prep` |
| "Score this discovery call and tell me what I missed" | `discovery-call-scoring` |
| "A buyer says we are too expensive. What do I say?" | `objection-handling` |
| "What launch tier is this feature, and what is the plan?" | `go-to-market-strategy` |
| "Give me positioning angles to choose between" | `positioning-ideas` |
| "Run a pre-mortem on our Q1 launch" | `pre-mortem` |
| "What changed around us this week?" | `signal-monitor` |
| "Tighten this Slack message to our VP" | `writing-assistant` |
| "Review this skill against the spec" | `meta-review` |

### On a sales call

- **Discovery call prep:** a point of view and a 7-stage plan before the call ([how it works](docs/discovery-call-prep.md)).
- **Discovery call scoring:** paste a call you ran and get the moves for the next one ([how it works](docs/discovery-call-scoring.md)).
- **Objection handling:** paste the buyer's words and get the next line ([how it works](docs/objection-handling.md)).

## Commands

With a Claude Code plugin install you can also type a command. Ten to start with:

| Command | What you get |
|---|---|
| `/product-marketing-context:build-brain` | Build or update your company brain from your site, pricing page or notes |
| `/pmm-positioning:define-icp` | Build or audit your ICP from research and deal evidence |
| `/pmm-positioning:write-positioning` | Write or audit positioning and messaging |
| `/pmm-competitive-intelligence:build-battlecard` | Build a one-page battlecard for a live deal |
| `/pmm-sales:prep-discovery` | Plan a discovery call from the company and buyer title |
| `/pmm-sales:handle-objection` | Get the next line when a buyer pushes back |
| `/pmm-sales:score-discovery` | Score a call you ran and get your next moves |
| `/pmm-sales:review-deal` | Find what could kill a deal and the next step |
| `/pmm-sales:review-pipeline` | See which open deals need a move this week |
| `/pmm-go-to-market:plan-launch` | Tier a launch and draft the go-to-market brief |

The rest are listed in each plugin folder's README.

## Available Skills

| Skill | Plugin | Description |
|-------|--------|-------------|
| [product-marketing-context](product-marketing-context/) | product-marketing-context | Build or audit your GTM brain |
| [ideal-customer-profile](pmm-positioning/skills/ideal-customer-profile/) | pmm-positioning | ICP from research: demographics, behaviors, JTBD, needs |
| [alternatives-map](pmm-positioning/skills/alternatives-map/) | pmm-positioning | Named alternatives map: direct competitors, adjacent tools, DIY, status quo |
| [buyer-personas](pmm-positioning/skills/buyer-personas/) | pmm-positioning | Buying committee map + alternatives-anchored persona cards |
| [market-context](pmm-positioning/skills/market-context/) | pmm-positioning | "Why now" narrative: market maturity, macro forces, category moment |
| [brand-voice](pmm-positioning/skills/brand-voice/) | pmm-positioning | Persona-adaptive voice guide: tone by buyer and channel |
| [positioning-messaging](pmm-positioning/skills/positioning-messaging/) | pmm-positioning | Positioning statements, messaging hierarchy, homepage copy |
| [proof-points](pmm-positioning/skills/proof-points/) | pmm-positioning | Sourced, gated claims registry: approved metrics, quotes, forbidden claims |
| [message-house](pmm-positioning/skills/message-house/) | pmm-positioning | Formats existing positioning into a Roof + Value Pillars table |
| [product-messaging-playbook](pmm-positioning/skills/product-messaging-playbook/) | pmm-positioning | Sales/CS-ready messaging playbook: problem, story, one named competitive comparison, discovery/objection script |
| [signal-monitor](pmm-intelligence/skills/signal-monitor/) | pmm-intelligence | Weekly read: at most five opportunities from signals you name |
| [competitive-profile](pmm-competitive-intelligence/skills/competitive-profile/) | pmm-competitive-intelligence | Roster of five key competitors with dated, sourced profiles, refreshed only where stale; answers team questions in Slack |
| [market-command-matrix](pmm-competitive-intelligence/skills/market-command-matrix/) | pmm-competitive-intelligence | Scores every competitor on buyer mindshare and resource strength and assigns the tier that decides how much effort it earns |
| [competitive-battlecard](pmm-competitive-intelligence/skills/competitive-battlecard/) | pmm-competitive-intelligence | One-page competitor battlecard for a live deal from your CRM, calls or notes, tailored to role, motion, persona and stage |
| [competitor-deep-dive](pmm-competitive-intelligence/skills/competitor-deep-dive/) | pmm-competitive-intelligence | Long-form, sourced deep-dive on one competitor for a named decision |
| [competitive-briefing](pmm-competitive-intelligence/skills/competitive-briefing/) | pmm-competitive-intelligence | Weekly leadership brief: verdict with the risk in euro, one recommended decision, what moved, the last call graded and the decisions still open |
| [media-monitoring](pmm-competitive-intelligence/skills/media-monitoring/) | pmm-competitive-intelligence | Scheduled sweep of your core competitors' public pages: a one-screen brief, the fix for each item drafted, and a line on what it could not see |
| [weekly-competitive-updates](pmm-competitive-intelligence/skills/weekly-competitive-updates/) | pmm-competitive-intelligence | Weekly C-suite competitor update from public sources: the last 7 days, every item dated and linked, decisions, fact versus interpretation, a threat board that remembers last week and a 30-day watchlist |
| [comparison-page-brief](pmm-competitive-intelligence/skills/comparison-page-brief/) | pmm-competitive-intelligence | A vs, alternatives or switch page for a named rival, built from your brain and competitor records, with a sourced claims ledger behind every row |
| [customer-context](pmm-sales/skills/customer-context/) | pmm-sales | Dated brief on one customer from your CRM, email, calls and chat, checked against your brain; Slack first |
| [prospect-research](pmm-sales/skills/prospect-research/) | pmm-sales | Pain hypothesis, angle and first question for one prospect from web search, CRM and enrichment, checked against your brain; EMEA-aware; Slack first |
| [deal-review](pmm-sales/skills/deal-review/) | pmm-sales | Weekly-ready deal review: what changed, the buyer's own words, what could kill the deal and one next step, with paste-ready CRM and email blocks; private pattern mirror; Slack first |
| [discovery-call-prep](pmm-sales/skills/discovery-call-prep/) | pmm-sales | Point of view and a 7-stage discovery call plan from the prospect company and the buyer's title, with a lead hypothesis, questions per stage and a fast no; learns from call outcomes; Slack first |
| [discovery-call-scoring](pmm-sales/skills/discovery-call-scoring/) | pmm-sales | Paste a discovery call you ran: a seven-stage score, your pattern, the moments that cost you and the moves for the next call; private to the seller; Slack first |
| [objection-handling](pmm-sales/skills/objection-handling/) | pmm-sales | The next line for a buyer objection, a call digest or a paste-ready email reply, with a library that learns from every deal; draft only, from Slack, a pasted line, a transcript or an email |
| [sales-collateral](pmm-sales/skills/sales-collateral/) | pmm-sales | The sales assets a rep sends or uses: one-pager, leave-behind, demo script, proposal, ROI calculator, deck outline and win-loss analysis, every claim sourced from your brain; sends every other ask to the skill that owns it |
| [pipeline-digest](pmm-sales/skills/pipeline-digest/) | pmm-sales | Digest of the open pipeline of a seller or a team from Salesforce, another CRM or a CSV: what changed, quiet, slow and past-due deals, the CRM fields to fix and five deals to act on; asks for what is missing and drafts a DM per owner; deals only; Slack first |
| [sales-research-digest](pmm-sales/skills/sales-research-digest/) | pmm-sales | Weekly plain-language report for the PMM on how the sales research skills are used, whether the advice held up and what to do next; outcomes from your CRM |
| [industry-newsletter](pmm-competitive-intelligence/skills/industry-newsletter/) | pmm-competitive-intelligence | Weekly industry newsletter for GTM leaders in one locked layout: numbered competitor tables, industry changes, pricing watch and role-owned actions; formatted for Google Doc, email or Slack |
| [gaccs-brief](pmm-toolkit/skills/gaccs-brief/) | pmm-toolkit | Campaign briefs (Goals, Audience, Creative, Channels, Stakeholders) |
| [writing-assistant](pmm-toolkit/skills/writing-assistant/) | pmm-toolkit | Sharpen any written communication; draft blog posts, landing pages, press releases, case studies, newsletters, social posts |
| [pmm-resume](pmm-toolkit/skills/pmm-resume/) | pmm-toolkit | Resume tailoring for PMM roles |
| [privacy-policy](pmm-toolkit/skills/privacy-policy/) | pmm-toolkit | GDPR/CCPA-aware privacy policies |
| [experiment-doc](pmm-execution/skills/experiment-doc/) | pmm-execution | Growth experiments, A/B tests, hypotheses |
| [positioning-ideas](pmm-growth/skills/positioning-ideas/) | pmm-growth | Divergent, ungated positioning angles before committing to positioning-messaging |
| [experiment-ideas](pmm-growth/skills/experiment-ideas/) | pmm-growth | Brain-grounded growth ideas: channel, message, cost-efficiency, ranked |
| [value-prop-statements](pmm-growth/skills/value-prop-statements/) | pmm-growth | Segment-specific value-prop variants of an already-set positioning |
| [pmm-metrics](pmm-growth/skills/pmm-metrics/) | pmm-growth | North Star Metric (7-criteria validated) + capped scorecard across 4 categories |
| [customer-stories](pmm-growth/skills/customer-stories/) | pmm-growth | Kickoff to customer approval for customer stories in one fixed structure; every stat and quote checked |
| [interview-summary](pmm-execution/skills/interview-summary/) | pmm-execution | Customer discovery synthesis using JTBD |
| [prd](pmm-execution/skills/prd/) | pmm-execution | Product requirements docs with embedded Solution Stories |
| [pre-mortem](pmm-execution/skills/pre-mortem/) | pmm-execution | Cross-functional risk analysis |
| [retro](pmm-execution/skills/retro/) | pmm-execution | Post-launch retrospectives |
| [pmm-okrs](pmm-execution/skills/pmm-okrs/) | pmm-execution | Quarterly OKR building |
| [stakeholder-maps](pmm-execution/skills/stakeholder-maps/) | pmm-execution | Political maps: champions, blockers |
| [prioritization-frameworks](pmm-execution/skills/prioritization-frameworks/) | pmm-execution | Score initiatives (RICE, ICE, Kano, and more) |
| [go-to-market-strategy](pmm-go-to-market/skills/go-to-market-strategy/) | pmm-go-to-market | Launch tier assignment, GTM strategy briefs |
| [gtm-motions](pmm-go-to-market/skills/gtm-motions/) | pmm-go-to-market | GTM motion stack selection scored against ICP deal economics |
| [beachhead-segment](pmm-go-to-market/skills/beachhead-segment/) | pmm-go-to-market | First customer wedge scoring |
| [workflow-orchestrator](pmm-go-to-market/skills/workflow-orchestrator/) | pmm-go-to-market | Chains multiple skills into full GTM programs |
| [meta-synthesis](pmm-meta/skills/meta-synthesis/) | pmm-meta | Pattern detection across skill sessions |
| [meta-learn](pmm-meta/skills/meta-learn/) | pmm-meta | Captures post-session learnings |
| [meta-review](pmm-meta/skills/meta-review/) | pmm-meta | Audits skills against [the skill spec](docs/SKILL-SPEC.md) |
| [meta-verify](pmm-meta/skills/meta-verify/) | pmm-meta | Quality gate on skill output |

## Connectors (optional)

A connector lets a skill use a service as you. Depending on the service, that can include sending email, posting to Slack, changing calendar events, updating CRM records, publishing pages, and deleting or sharing files. You connect each one yourself and approve what it gets on the vendor's own sign-in screen. You can disconnect at any time, and no skill needs one. `pmm-positioning` lists what each of its eleven connectors can do in [its README](pmm-positioning/README.md#connectors-optional).

Skills work without connectors. Connect tools and they pull candidate facts for you to confirm instead of asking you to type them.

| I want to… | Read |
|---|---|
| See which plugin wires which tool, and how to sign in | [docs/connect-your-tools.md](docs/connect-your-tools.md) |
| Add or change a connector (edit `connectors.json` only) | [docs/add-a-connector.md](docs/add-a-connector.md) |
| See every connector category the skills use | [docs/CONNECTORS.md](docs/CONNECTORS.md) |
| Answer competitor questions in a Slack thread | [docs/slack-setup.md](docs/slack-setup.md) |

## Make them yours

The skills use `~~category` placeholders (like `~~CRM`) instead of vendor names, so you can swap in your own stack.

- **Guide:** [docs/make-it-yours.md](docs/make-it-yours.md)
- **Chain several skills into one program:** use `workflow-orchestrator` in `pmm-go-to-market`

## Contributing

Contributions are welcome: new skills, better frameworks, fixes and connector ideas.

1. Fork the repo.
2. Add your skill under `<plugin>/skills/<skill-name>/`, in the plugin it belongs to.
3. Write a `SKILL.md` with YAML frontmatter (`name` and `description`) and the instructions. Put the **Never invent** line above the first section.
4. Run `python3 .github/scripts/check_structure.py`, then open a pull request.

New skills and larger changes: open an issue first, so we can agree the approach. The rules are in [the contributing guide](.github/CONTRIBUTING.md) and [the skill spec](docs/SKILL-SPEC.md). Connector rules are in [AGENTS.md](AGENTS.md).

**Good first issues:** see the [open issues labeled "good first issue"](https://github.com/stefanoskarakasis/Product-Marketing-Skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

Found a bug or have an idea? [Open an issue](https://github.com/stefanoskarakasis/Product-Marketing-Skills/issues).

## About

This marketplace evolves with practice and AI capabilities.

Selected skills based on the work of:

- Marty Cagan: [INSPIRED](https://www.amazon.com/INSPIRED-Create-Tech-Products-Customers/dp/1119387507/) and [TRANSFORMED](https://www.amazon.com/dp/1119697336/)
- Ash Maurya: [Running Lean](https://www.amazon.com/dp/B004J4XGN6/)
- Anthony W. Ulwick: [Jobs to Be Done](https://jobs-to-be-done-book.com/)
- Alistair Croll & Benjamin Yoskovitz: [Lean Analytics](https://www.amazon.com/Lean-Analytics-Better-Startup-Faster/dp/1449335675/)
- April Dunford: [Obviously Awesome](https://www.aprildunford.com/)
- Rick Mans: [Already Ready](https://alreadyready.me/)
- Corey Haines: [Marketing Skills](https://github.com/coreyhaines31/marketingskills)
- Kyle Asay: [Sales Introverts](https://salesintroverts.com/)
- Emily Kramer: [MKT1](https://newsletter.mkt1.co/)
- Pawel Huryn: [Product Compass](https://www.productcompass.pm/)
- Shane Parrish: [Farnam Street](https://fs.blog/)
- OpenClaudia: [openclaudia-skills](https://github.com/OpenClaudia/openclaudia-skills), the layout of the quick start, agent list, contributing and author sections

## Author

Created and maintained by [Stefanos Karakasis](https://stefanoskarakasis.substack.com/), who writes [Stefanos's Stack](https://stefanoskarakasis.substack.com/).

Questions or problems: [open an issue](https://github.com/stefanoskarakasis/Product-Marketing-Skills/issues) or message the author through Substack. Privacy: [PRIVACY.md](PRIVACY.md).

Not affiliated with or endorsed by Anthropic.

## License

[MIT](LICENSE)
