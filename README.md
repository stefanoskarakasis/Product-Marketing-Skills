# Product Marketing Skills for AI Agents

**Product marketing that compounds.**

Build your company brain once. Positioning, battlecards, call prep and launch plans then start from your product, your buyer and your voice.

Free and MIT licensed, for B2B SaaS product marketers, PMM leaders and GTM operators. Skills ask before writing to any tool, and nothing in your brain changes without your yes. [How connectors stay safe](docs/connect-your-tools.md#start-read-only)

Built by [Stefanos Karakasis](https://stefanoskarakasis.substack.com/).

## Start here

### Claude app (no terminal, paid plan)

1. Open **Customize → Plugins → Add → Add marketplace → Add from a repository**.
2. Enter `stefanoskarakasis/Product-Marketing-Skills`.
3. Add **PMM Brain** and **Product Marketing**. Then add the plugin for your [first job](#pick-your-first-job).
4. Work in a Cowork folder, or keep your brain file in a Project, so it carries over.

On a Team or Enterprise plan, your workspace owner may need to allow this first.

### Claude Code or Codex

```bash
npx skills add stefanoskarakasis/Product-Marketing-Skills
```

Pick your agent when asked, and select all skills. Asking your agent to run this for you? Add `-a claude-code`, or the skills may land where Claude Code does not look.

## See a result first

Open the [example brain](examples/example-brain.md) (Ledgerlane, a fictional company), copy the whole file, paste it into Claude and say:

> Use this as my brain. Build our message house.

You get a Roof and Pillars table, with anything missing listed under "Still needed".

## Make it yours (about 15 minutes)

> Build my brain from our website and pricing page.

This runs `product-marketing-context`, which writes `/foundation/brain.md` only after you confirm. Every other skill reads it first. [Why a brain?](docs/why-a-brain.md)

## Pick your first job

| Your job | Plugin | Say this |
|---|---|---|
| Position the product | Product Marketing | "Write positioning for our new product" |
| Win a competitive deal | PMM Competitive Intelligence | "Build me a battlecard against Acme" |
| Prep a discovery call | PMM Sales | "Prep my discovery call with the VP Finance at Tidewell Foods" |
| Plan a launch | PMM Go-to-Market | "What launch tier is this feature, and what is the plan?" |

- **More jobs:** [pick by job](docs/pick-by-job.md)
- **Connect your CRM, calls or Slack (optional):** [connectors guide](docs/connect-your-tools.md)
- **Fit it to your stack:** [make it yours](docs/make-it-yours.md)

## Beta: tell me what broke

[Open an issue](https://github.com/stefanoskarakasis/Product-Marketing-Skills/issues) and say which app you used and where you stopped. One line is enough. If it saved you an hour, star the repo so the next PMM finds it.

## Available Skills

<details>
<summary>Show the full catalog</summary>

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
| [competitive-battlecard](pmm-competitive-intelligence/skills/competitive-battlecard/) | pmm-competitive-intelligence | One-page competitor battlecard for a live deal, tailored to role, motion, persona and stage |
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
| [meta-review](pmm-meta/skills/meta-review/) | pmm-meta | Audits skills against `SKILL-SPEC.md` |
| [meta-verify](pmm-meta/skills/meta-verify/) | pmm-meta | Quality gate on skill output |

</details>

## Installation

<details>
<summary>Other ways to install, and per-agent folders</summary>

Claude Code and Codex are tested. The one-line `npx skills add` install is under [Start here](#start-here). These are the alternatives.

### Option 1: Plugin marketplace (Claude Code)

Plugin installs call a skill as `/plugin-name:skill-name`, for example `/pmm-positioning:ideal-customer-profile`. `npx` and copy installs use `/skill-name`.

On Claude Code 2.1.275 or later, one line adds the marketplace and one plugin: `/plugin install product-marketing-context --marketplace stefanoskarakasis/Product-Marketing-Skills`

```bash
/plugin marketplace add stefanoskarakasis/Product-Marketing-Skills
/plugin install product-marketing-context   # install first: everything reads its brain
/plugin install pmm-positioning
/plugin install pmm-toolkit
/plugin install pmm-execution
/plugin install pmm-go-to-market
/plugin install pmm-growth
/plugin install pmm-intelligence
/plugin install pmm-competitive-intelligence
/plugin install pmm-sales
/plugin install pmm-meta
```

> [!IMPORTANT]
> Install `product-marketing-context` first: every other plugin reads the brain it builds. `pmm-meta` can be installed alongside any combination of the others; it doesn't depend on which ones you have.

**Connectors load per plugin.**

- `product-marketing-context` (the brain) wires the whole catalog, so installing it alone gives you every connector.
- Each other plugin wires only what its skills read.
- If you instead load the repo root as one plugin, the root `.mcp.json` carries the same catalog. Pick one path: using both declares the same servers twice.

> [!TIP]
> **Want to see output before you build a brain?** Open [`examples/`](examples/): a finished brain for a fictional company and five prompts to try.

### Option 2: Clone and Copy

Each agent reads skills from its own folder. Copy the skill folders there.

| Agent | Project folder | Personal folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |

```bash
git clone https://github.com/stefanoskarakasis/Product-Marketing-Skills.git
mkdir -p .claude/skills                                   # Codex: .agents/skills
cp -r Product-Marketing-Skills/product-marketing-context .claude/skills/
cp -r Product-Marketing-Skills/pmm-positioning/skills/* .claude/skills/
```

Repeat the last line for each plugin you want (`pmm-execution`, `pmm-competitive-intelligence`, and so on). The brain is copied whole because its helper scripts live inside it. Folders are as documented by [Claude Code](https://code.claude.com/docs/en/skills) and Codex at the time of writing; `npx skills add` under [Start here](#start-here) picks the right folder for you.

> [!NOTE]
> **Cursor:** the skills are plain `SKILL.md` folders, so the copy method above works there too (Cursor documents `.cursor/skills/` and `.agents/skills/`, and also reads `.claude/skills/`). The repo also ships Cursor plugin manifests (`.cursor-plugin/`); they pass the JSON schemas in Cursor's public `cursor/plugins` repo, but they have not been tested inside Cursor itself. Connectors: Cursor reads `mcp.json`, not the `.mcp.json` files shipped here, so add your connector in Cursor's own MCP settings. Tell us what you see.

### Option 3: Fork and Customize

1. Fork this repository
2. Customize skills for your specific PMM needs
3. Clone your fork into your projects

</details>

## Contributing

Contributions are welcome: new skills, better frameworks, fixes and connector ideas.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SKILL-SPEC.md](SKILL-SPEC.md) first.
2. Connector rules are in [AGENTS.md](AGENTS.md).
3. A structure check runs on every change. Locally: `python3 .github/scripts/check_structure.py`.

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
- Pawel Huryn: [Product Compass](https://www.productcompass.pm/)
- Shane Parrish: [Farnam Street](https://fs.blog/)

Curated by Stefanos Karakasis from [Stefanos's Stack](https://stefanoskarakasis.substack.com/).

## License

[MIT](LICENSE)
