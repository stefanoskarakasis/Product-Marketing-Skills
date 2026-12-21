# pmm-positioning

Know who you sell to, who else they consider and why you win. Positioning and messaging on April Dunford's framework, with five output modes, grounded in your ICP, alternatives, buying committee, market narrative and voice.

## Start here

- Mapping who you really compete with? → `/pmm-positioning:map-alternatives`
- Defining your ideal customer? → `/pmm-positioning:define-icp`
- Mapping the buying committee? → `/pmm-positioning:build-personas`
- Building the why-now story? → `/pmm-positioning:write-whynow`
- Defining how you sound? → `/pmm-positioning:define-voice`
- Writing or auditing positioning? → `/pmm-positioning:write-positioning`
- Putting positioning on one page? → `/pmm-positioning:build-messagehouse`
- Handing sales a playbook for a feature? → `/pmm-positioning:build-playbook`
- Checking a claim is safe to use? → `/pmm-positioning:verify-proof`

> [!NOTE]
> 💬 **Try these three:**
>
> 1. "Map our alternatives from these win/loss notes: [paste]"
> 2. "Build my ICP from our last ten closed-won deals: [paste]"
> 3. "Put this positioning on one page as a message house: [paste]"
>
> No brain yet? [See a finished example](../docs/examples/example-brain.md).
>
> 🧠 **Brain:** all 9 skills read your brain (`product-marketing-context`); without one they still run.

## Skills (9)

- **alternatives-map** — Turn win/loss notes, calls and reviews into a named map of competitors, adjacent tools, DIY and the status quo.
- **brand-voice** — Build a voice and tone guide that shifts by buyer and channel, with forbidden language.
- **buyer-personas** — Map the buying committee, then build alternatives-anchored personas ready for positioning.
- **ideal-customer-profile** — Build, enrich or audit an ICP from research across demographics, behaviors, jobs to be done and needs.
- **market-context** — Build the why-now layer: market maturity, macro forces, buying triggers and the narrative arc.
- **message-house** — Lay out your positioning as one table: the core story on top and three reasons to believe below.
- **positioning-messaging** — Build or audit positioning, messaging hierarchies, homepage copy and persona cards with Dunford's framework, in five modes.
- **product-messaging-playbook** — Assemble one Sales and CS playbook for a feature: problem, story, one named comparison, discovery questions and objection handling.
- **proof-points** — Build and audit a sourced registry of the metrics, quotes and case results your messaging relies on, and check if a stat is safe to use.

## Commands (9)

- `/pmm-positioning:define-icp` — Build your ICP from research data.
- `/pmm-positioning:map-alternatives` — Build or deepen your competitive alternatives map — direct competitors, adjacent tools, DIY, and status   quo — from win/loss notes, call transcripts, or reviews.
- `/pmm-positioning:build-personas` — Map the buying committee and build personas.
- `/pmm-positioning:write-whynow` — Build the market narrative and "why now" arc.
- `/pmm-positioning:define-voice` — Build or audit the voice and tone guide.
- `/pmm-positioning:write-positioning` — Build or audit positioning and messaging. Supports five modes (build, audit, fletch, sales-enablement, homepage) — the right one runs based on what you ask for.
- `/pmm-positioning:verify-proof` — Add, verify, or audit the sourced claims registry your messaging draws from.
- `/pmm-positioning:build-messagehouse` — Format existing positioning into a Roof + Value Pillars table.
- `/pmm-positioning:build-playbook` — Assemble a Sales/CS-ready playbook: problem, story, named competitive comparison, and a discovery/objection script.

## Connectors (optional)

> [!TIP]
> 🔌 **Every skill works without connectors.** Paste what you have and the output keeps its shape.
>
> ⚙️ Install this plugin on its own to load its `.mcp.json`.
>
> 🔑 Sign-in steps are in [`docs/connect-your-tools.md`](../docs/connect-your-tools.md). Which skill reads what is in [`CONNECTORS.md`](CONNECTORS.md).

### What these connectors can do in your name

Connecting a service lets Claude use that service's tools as you. You connect each one yourself and can disconnect it at any time. This plugin's `.mcp.json` defines eleven:

| Connector | What Claude can read | What it can also send, create, change, publish or delete |
|---|---|---|
| Gmail | Search and open email threads and labels | Create drafts and label messages. It can also send, reply to and forward email. |
| Slack | Search messages and files, read channels and threads | Send and schedule messages. Create and update canvases. |
| Google Calendar | Your calendars, events and free time | Create, change and delete events. Respond to invitations. Changes to events with guests can notify them. |
| HubSpot | Contacts, companies, deals, tickets, notes and calls | Create and update those records and notes. Create campaigns. Publish landing pages, website pages and blog posts. |
| Intercom | Conversations, contacts, companies and Help Center articles | Create and update Help Center articles. |
| Notion | Pages and databases | Create, edit, move and delete pages and databases. Add comments. |
| Google Drive | Search for and open files | Create, edit, trash and share files, including changing who can open them. |
| Granola | Meeting notes and transcripts | Move notes in and out of folders and edit note details. Granola has a "Make changes over MCP" switch: turn it off and the connector is read-only. |
| Gong | Insights about your calls, accounts and deals | Nothing. It is read-only. |
| Semrush | Keyword, traffic and competitor data | Nothing. It is read-only. |
| Ahrefs | Backlink, keyword and traffic data | Nothing. It is read-only. |

Each vendor decides which tools its server offers, and the list changes over time. What you get also depends on your permissions in that service. Open the connector's tool list in Claude's settings to see exactly what yours offers.

**How the skills use them.** The skills are written to read only, and to ask before anything is sent, created, changed or deleted. That is a rule the skills follow, not a limit the servers enforce. The servers can make every change in the table whatever the skills say.

**To stay in control.** Connect only the services you use. Turn individual tools off in Claude's connector settings. Sign in with an account whose permissions you are happy for Claude to have.

## Author

Stefanos Karakasis — [Stefanos's Stack on Substack](https://stefanoskarakasis.substack.com/)

Support: [open an issue](https://github.com/stefanoskarakasis/Product-Marketing-Skills/issues) or message the author through Substack. Privacy: [PRIVACY.md](PRIVACY.md).

## License

MIT
