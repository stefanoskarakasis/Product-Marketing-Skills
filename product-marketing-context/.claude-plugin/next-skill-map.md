# Next-Skill Map

Read by any skill's final output step to surface what to run next. Not a skill itself —
a lookup table. Update this file, not the individual skills, when sequencing changes.

## After product-marketing-context (brain built, edited or audited)
**Next options (not a single path — ask which applies):**
- proof-points — if Section 6 is thin, unsourced, or holds `[NEEDS PROOF]` entries
- alternatives-map — if Section 3 lists fewer than three named alternatives or no status quo
- positioning-messaging — if Sections 1 to 6 are solid and there is no positioning statement yet
- pmm-okrs — if Section 7 (Strategy) is filled and this quarter's goals need turning into OKRs
- prospect-research — if Sections 2 and 3 are solid and you want to try the brain on a real company before a first touch
**Prompt to surface:** "Next, pick one: tighten your proof points (proof-points), map your alternatives (alternatives-map), build positioning (positioning-messaging), turn this quarter's goals into OKRs (pmm-okrs), or test the brain on a real prospect (prospect-research)?"

## After ideal-customer-profile (brain Section 2 deepened)
**Next:** beachhead-segment
**Because:** You now have a research-backed demographic, behavioral, and JTBD
profile — real inputs for scoring candidate segments instead of guessing.
**Prompt to surface:** "Next: score candidate segments against this ICP?"

## After positioning-ideas (options generated, strongest identified)
**Next:** positioning-messaging (BUILD mode)
**Because:** positioning-ideas produces disposable, ungated options —
none of them are shippable copy until the chosen direction passes
positioning-messaging's 7-point verification gate.
**Prompt to surface:** "Next: run [chosen option] through positioning-messaging's BUILD mode to make it real, gated copy?"

## After beachhead-segment (confirmed segment written to brain)
**Next options (not a single path — ask which applies):**
- gtm-motions — if which channels/motions to invest in isn't decided yet (recommended before positioning, since positioning-messaging's SALES-ENABLEMENT mode benefits from a chosen motion)
- buyer-personas — if the deal involves an actual buying committee worth mapping (most B2B/enterprise cases)
- positioning-messaging — if the committee is simple/known, you already have a direction, and you're ready to build messaging directly
- positioning-ideas — if you want to see a few divergent positioning angles before committing to one (run this first, then positioning-messaging on the winner)
**Prompt to surface:** "Next, pick one: score acquisition motions first (gtm-motions), map the buying committee (buyer-personas), or go straight to positioning (positioning-messaging)?"

## After buyer-personas (committee mapped, personas built)
**Next options (not a single path — ask which applies):**
- market-context — if the "why now" narrative hasn't been built or feels stale
- brand-voice — if tone hasn't been mapped to this committee yet
- positioning-messaging — if narrative and voice are already solid and you're ready to write
**Prompt to surface:** "Next, pick one: build the market narrative (market-context), map voice to this committee (brand-voice), or go straight to positioning (positioning-messaging)?"

## After market-context (brain Section 5 deepened)
**Next:** positioning-messaging
**Because:** You now know why this moment matters — the narrative arc feeds
directly into how positioning frames the "why now."
**Prompt to surface:** "Next: build positioning using this narrative as the frame?"

## After brand-voice (brain Section 4 deepened)
**Next:** positioning-messaging
**Because:** You now know how to sound for each persona and channel —
positioning and messaging output should be written in this voice from the start.
**Prompt to surface:** "Next: build positioning and messaging in this voice?"

## After positioning-messaging (BUILD or FLETCH mode completed)
**Next options (not a single path — ask which applies):**
- go-to-market-strategy — if the launch itself still needs tiering and a channel plan
- product-messaging-playbook — if Sales/CS need a handoff document now (problem, story, named-competitor comparison, discovery/objection script), independent of whether the full GTM brief has been built yet
**Prompt to surface:** "Next, pick one: build the GTM plan for [product/segment] (go-to-market-strategy), or assemble a Sales/CS handoff doc now (product-messaging-playbook)?"

## After experiment-ideas (ideas generated, ranked, handoff stated)
**Next:** experiment-doc
**Because:** You have a ranked idea list, but nothing has been
pressure-tested yet — experiment-doc scores the strongest candidate
before it gets real budget or engineering time.
**Prompt to surface:** "Next: pressure-test [strongest idea] with experiment-doc?"

## After value-prop-statements (variants generated, trace-checked)
**Next options (not a single path — ask which applies):**
- experiment-doc — if a variant should become a real A/B test, not just shipped copy
- (no automatic next skill) — if variants are going straight into a sales deck or onboarding flow as-is
**Prompt to surface:** "Next: turn one of these variants into a real
A/B test with experiment-doc, or are these ready to ship as-is?"

## After positioning-messaging (AUDIT mode completed)
**Next:** none — audit is a checkpoint, not a chain step.
**Prompt to surface:** N/A

## After gtm-motions (stack selected, 90-day plan delivered)
**Next:** go-to-market-strategy
**Because:** gtm-motions' output feeds directly into go-to-market-strategy's
Channel Strategy section — this skill selects the motion, that skill
builds the full tiered launch brief around it.
**Prompt to surface:** "Next: build the full GTM strategy brief using this motion stack?"

## After go-to-market-strategy (tier assigned, brief delivered)
**Next options (not a single path — ask which applies):**
- stakeholder-maps — if the launch needs cross-functional alignment before it ships
- pre-mortem — if this is a T1/T2 launch and risk review hasn't happened yet
- experiment-doc — if part of the launch is a testable hypothesis, not a full commit
**Prompt to surface:** "Next, pick one: stakeholder alignment (stakeholder-maps),
risk review (pre-mortem), or scope a test first (experiment-doc)?"

## After product-messaging-playbook (playbook delivered)
**Next:** conditional — only if Step 2's success targets were later measured, or the Sales Enablement Kit shipped with a `[MISSING]` objection-handling subsection.
**Because:** A `[TARGET — not yet measured]` number becomes a real proof-points candidate only once the feature has shipped and the result is actual, not projected. A missing objection subsection means no sourced SALES-ENABLEMENT output existed yet at assembly time.
**Prompt to surface:** "Now that this has shipped and you have real numbers: register the measured result with proof-points (Add mode)?" — or, if objection handling shipped MISSING — "Run positioning-messaging SALES-ENABLEMENT mode to get sourced objection handling, then re-run this playbook?"

## After pre-mortem (action plans delivered)
**Next:** none automatically — pre-mortem is a gate, not a chain link. If launch-blocking
tigers exist, the user resolves those before returning to go-to-market-strategy.

## After a launch ships (no single skill owns this trigger)
**Next:** retro
**Because:** Compounding only works if outcomes get logged.
**Prompt to surface:** surfaced by the user's own workflow, not auto-chained — retro
has no clean "completion" of a prior skill to hook into.

## After pmm-metrics (North Star and scorecard delivered)
**Next options (not a single path — ask which applies):**
- pmm-okrs (pmm-execution) — if it's time to set the quarter's Key
  Results as expected change against the metrics just defined
- experiment-doc (pmm-execution) — if a specific Input Metric needs a
  test designed to move it
- go-to-market-strategy — if the scorecard was built ahead of a launch
  and the launch itself still needs tiering and a channel plan
**Prompt to surface:** "Next, pick one: set this quarter's Key Results
against these metrics (pmm-okrs), design a test to move one specific
Input Metric (experiment-doc), or scope the launch these metrics will
track (go-to-market-strategy)?"

## After alternatives-map (brain Section 3 deepened)
**Next options (not a single path — ask which applies):**
- positioning-ideas (pmm-growth) — if a direction hasn't been chosen yet
  and divergent options against the mapped alternatives would help
- positioning-messaging (pmm-positioning) BUILD mode — if a direction is
  already clear and it's time for gated, shippable copy
- competitive-battlecard (pmm-competitive-intelligence) — if a named competitor is in a live deal and a seller needs a one-page play against it
**Prompt to surface:** "Next, pick one: generate a few divergent
positioning angles against these alternatives (positioning-ideas), go
straight to a gated positioning statement if you already know the
direction (positioning-messaging), or build a seller's one-page card for a
named competitor (competitive-battlecard)?"

## After proof-points (brain Section 6 deepened)
**Next options (not a single path — ask which applies):**
- message-house — if the goal is a one-page formatted deliverable and positioning is already set; the Pillars table can now cite sourced, gated proof instead of pulling from a thin, unenforced registry
- positioning-messaging — if positioning itself still needs building or auditing, now with a real claims registry to cite from
- competitive-battlecard — if a seller card was held back because its proof was unregistered; it can now use the approved entries
**Prompt to surface:** "Next, pick one: format this into a message house (message-house), build/audit positioning with this registry backing it (positioning-messaging), or build the seller card that uses these approved claims (competitive-battlecard)?"

## After customer-stories (story drafted or audited, packet saved)
**Next options (not a single path — ask which applies):**
- proof-points — to register the stats and approved quotes from the packet in brain Section 6, once the customer and legal have signed off
- writing-assistant — if the story now needs a LinkedIn post, press release, newsletter item or other format built from it
**Prompt to surface:** "Next, pick one: register the confirmed stats and quotes (proof-points), or turn this story into another format (writing-assistant)?"

## After signal-monitor (weekly opportunities listed)
**Next options (not a single path — ask which applies):**
- alternatives-map — if an opportunity says a competitor repackaged, repriced or entered
- positioning-messaging — if an opportunity says your message no longer separates you
- pmm-okrs — if an opportunity changes what this quarter should aim at
- competitive-battlecard — if an opportunity says a named competitor moved and a live deal is affected
- media-monitoring — if you want the competitor pages behind these signals swept on a schedule, with the fix for each drafted
**Prompt to surface:** "Next, pick one if an opportunity needs action: update your alternatives (alternatives-map), rework the message (positioning-messaging), adjust the quarter's goals (pmm-okrs), or refresh the seller card for that competitor (competitive-battlecard)?"

## After competitive-profile (profiles saved, board shown)
**Next options (not a single path — ask which applies):**
- competitive-battlecard — if a named competitor is in a live deal and a seller needs a one-page play against it
- alternatives-map — if Section 3 names no direct competitors, or the roster check shows the map is out of date
- proof-points — if the profiles left `[NEEDS PROOF]` items worth registering in Section 6
- signal-monitor — if you want the market read weekly between refreshes
- competitive-briefing — if leadership needs the weekly read on these competitors, with a recommendation and the open decisions
- industry-newsletter — if GTM leaders across Product, Sales and RevOps need a weekly market read, not only the competitor view
- media-monitoring — if you want these competitors' public pages swept weekly and the fixes drafted
**Prompt to surface:** "Next, pick one: build a seller card for a live deal (competitive-battlecard), rework the map (alternatives-map), register the claims the profiles could not use (proof-points), track the market weekly (signal-monitor), brief leadership (competitive-briefing), send GTM leaders the weekly newsletter (industry-newsletter), or sweep these competitors weekly (media-monitoring)?"

## After market-command-matrix (matrix saved, tiers shown)
**Next options (not a single path — ask which applies):**
- competitive-profile — if All Out Attack competitors need profiles or a roster seat (it holds five)
- competitive-battlecard — if an All Out Attack or Harvest competitor is in a live deal
- media-monitoring — if you want each competitor's public pages swept at the depth its tier earns
- alternatives-map — if a competitor surveyed as relevant is missing from Section 3
- signal-monitor — if you want the market read weekly between matrices
**Prompt to surface:** "Next, pick one: give the top competitors a profile (competitive-profile), build a seller card for a live deal (competitive-battlecard), sweep their pages weekly (media-monitoring), fix the alternatives map (alternatives-map), or track the market weekly (signal-monitor)?"

## After competitor-deep-dive (document delivered, record saved)
**Next options (not a single path — ask which applies):**
- competitive-battlecard — if a live deal needs the one-page card; it reads this deep-dive's Card feed block
- alternatives-map — if the competitor was missing from Section 3, or the Brain check showed the map is out of date
- proof-points — if the deep-dive left `[NEEDS PROOF]` or `[NEEDS APPROVAL]` items worth registering in Section 6
- competitive-profile — if this competitor has no current profile, or you want your five key competitors kept fresh
- signal-monitor — if you want this competitor's moves tracked weekly
- meta-verify — a second quality gate, before the deep-dive leaves the PMM team for an exec, RFP or pricing decision
- meta-learn — a deeper capture of what this session taught
**Prompt to surface:** "Next, pick one: build the seller card (competitive-battlecard), map your alternatives properly (alternatives-map), register the claims it could not use (proof-points), keep the profiles current (competitive-profile), track this competitor weekly (signal-monitor), or run a second quality check before this leaves the team (meta-verify)?"

## After competitive-battlecard (card delivered, record saved)
**Next options (not a single path — ask which applies):**
- alternatives-map — if the competitor was missing from Section 3, or the card exposed a conflict with the map
- proof-points — if the card left `[NEEDS PROOF]` or `[NEEDS APPROVAL]` items worth registering in Section 6
- positioning-messaging — if the card showed the message does not separate you from this competitor (SALES-ENABLEMENT mode builds persona cards and a competitive playbook)
- signal-monitor — if you want this competitor's moves tracked weekly
- competitive-profile — if this competitor has no current profile, or you want your five key competitors kept fresh
**Prompt to surface:** "Next, pick one: map your alternatives properly (alternatives-map), register the claims the card could not use (proof-points), fix a message that does not separate you (positioning-messaging), or track this competitor weekly (signal-monitor)?"

## After competitive-briefing (brief delivered, record and ledgers saved)
**Next options (not a single path — ask which applies):**
- competitor-deep-dive — if the decision needs the long, sourced evidence behind it
- competitive-battlecard — if a seller needs the play for a competitor named in the brief
- competitive-profile — if the Held list shows profile lines past their window, or a competitor is missing from the roster
- proof-points — if the brief left `[NEEDS PROOF]` items worth registering in Section 6
- meta-verify — a second quality gate, before the brief goes to the board
- meta-learn — a deeper capture of what this session taught
**Prompt to surface:** "Next, pick one: build the evidence behind the decision (competitor-deep-dive), give sellers the play (competitive-battlecard), refresh the stale profile lines (competitive-profile), register the claims it could not use (proof-points), or run a second quality check before it goes to the board (meta-verify)?"

## After industry-newsletter (issue delivered, record and loop files saved)
**Next options (not a single path — ask which applies):**
- competitive-profile — if the held items show profile lines past their window, or a competitor is missing from the roster
- competitor-deep-dive — if the decision question needs the long, sourced evidence behind it
- competitive-briefing — if the CEO or board needs the euro-quantified version of the top move, leadership only
- competitive-battlecard — if a competitor row shows a move sellers will meet in live deals and they need the play
- proof-points — if the issue left `[NEEDS PROOF]` items worth registering in Section 6
- meta-verify — a second quality gate, before the issue is forwarded beyond the team
- meta-learn — a deeper capture of what this session taught
**Prompt to surface:** "Next, pick one: refresh the stale profile lines (competitive-profile), build the evidence behind the decision (competitor-deep-dive), brief the CEO in euro (competitive-briefing), give sellers the play (competitive-battlecard), register the claims it could not use (proof-points), or run a second quality check before it is forwarded (meta-verify)?"

## After customer-context (customer brief delivered or answered in Slack)
**Next options (not a single path — ask which applies):**
- competitive-battlecard — if a rival is active in this customer's renewal or expansion and the seller needs the card
- competitive-profile — if a rival or a price change should be logged for the PMM to approve
- customer-stories — if the customer stated an outcome or showed an advocate signal
- proof-points — if the customer stated a measured outcome that is not yet in the registry
- interview-summary — if this was a churn or near-churn call worth a structured debrief
- product-marketing-context — to confirm a proposed objection or customer phrase into the brain
**Prompt to surface:** "Next, pick one: build the rival card (competitive-battlecard), log the intel (competitive-profile), start a story (customer-stories), register the outcome (proof-points), debrief a churn call (interview-summary), or confirm what this customer taught the brain (product-marketing-context)?"

## After prospect-research (prospect brief delivered or answered in Slack)
**Next options (not a single path — ask which applies):**
- discovery-call-prep — if a meeting is booked and the seller needs the point of view and the questions for the call
- competitive-battlecard — if an incumbent or rival tool was found and the seller needs the card for the first conversation
- writing-assistant — if the seller wants the hypothesis and first question turned into a message in their own voice
- buyer-personas — if a deep brief showed a committee worth mapping before outreach
- stakeholder-maps — if several stakeholders need a plan, not one message
- experiment-doc — if the hypothesis is worth testing on about ten accounts before scaling
- competitive-profile — if a competitor was seen at this prospect and should be logged for the PMM to approve
- product-marketing-context — to confirm a proposed trigger into the brain
- sales-research-digest — for the PMM, weekly, to see how sellers use these briefs and what to change
**Prompt to surface:** "Next, pick one: build the rival card (competitive-battlecard), turn this into a message (writing-assistant), map the committee (buyer-personas), plan the stakeholders (stakeholder-maps), test the hypothesis on ten accounts (experiment-doc), log the rival (competitive-profile), confirm a trigger for the brain (product-marketing-context), or see how the team uses these briefs (sales-research-digest)?"

## After deal-review (review or since delivered)
**Next options (not a single path — ask which applies):**
- discovery-call-prep — if the next call needs a plan: the gap to close and three questions
- competitive-battlecard — if a named rival is in the deal and the seller needs the card for the next call
- buyer-personas or stakeholder-maps — if the review shows a missing buyer role or a single thread
- writing-assistant — if the seller wants the next step or the questions turned into a message in their own voice
- customer-context — if the deal closed won and a handover brief is needed
**Prompt to surface:** "Next, pick one: build the rival card (competitive-battlecard), map the committee (buyer-personas or stakeholder-maps), turn the next step into a message (writing-assistant), or start the customer brief (customer-context)."

## After pipeline-digest (digest, hygiene list or forecast sheet delivered, files saved)
**Next options (not a single path — ask which applies):**
- deal-review — if one deal on the list needs a full check: is it real, and what could kill it
- discovery-call-prep — if a deal in the five needs a plan for its next call
- buyer-personas or stakeholder-maps — if the digest shows many deals with a single contact role
- writing-assistant — if the seller wants the next step or a DM turned into a message in their own voice
- sales-research-digest — if the PMM's weekly report should include the pipeline counts
**Prompt to surface:** "Next, pick one: check one deal (deal-review), plan the next call (discovery-call-prep), map the committee (buyer-personas or stakeholder-maps), or turn a next step into a message (writing-assistant)?"

## After sales-research-digest (weekly sales report delivered, file saved)
**Next options (not a single path — ask which applies):**
- product-marketing-context — to confirm a proposed change to who you sell to or your list of rivals
- alternatives-map — if a tool at three or more companies is missing from your list of rivals
- competitive-profile — if a known competitor appeared at three or more companies
- ideal-customer-profile — if companies keep falling outside the size you usually sell to
- prospect-research — if the report showed a red company worth a second look
- meta-synthesis — to see the same week across every skill, not only the sales ones
**Prompt to surface:** "Next, pick one: confirm a change for the brain (product-marketing-context), add a missing tool (alternatives-map), log a rival (competitive-profile), check who you sell to (ideal-customer-profile), look again at a red company (prospect-research), or see all skills this week (meta-synthesis)?"

## After objection-handling (a play, call digest or reply draft delivered)
**Next options (not a single path — ask which applies):**
- competitive-battlecard — if a named rival was raised and the seller needs the card
- writing-assistant — if the draft should be polished in the seller's own voice
- deal-review — if the objection puts the whole deal in doubt
- product-marketing-context — to confirm a proposed objection, customer phrase or the objection owner (Section 8 `context_owners`)
- proof-points — if a play was marked unverified for lack of a sourced claim
**Prompt to surface:** "Next, pick one: build the rival card (competitive-battlecard), polish the draft (writing-assistant), review the whole deal (deal-review), confirm a proposal for your brain (product-marketing-context), or source the missing claim (proof-points)."

## After media-monitoring (brief delivered, records saved)
**Next options (not a single path — ask which applies):**
- signal-monitor — if more than one thing moved and you want them ranked against this quarter's priorities
- competitive-battlecard — if a pricing or launch item needs the card rebuilt rather than patched
- competitive-profile — if a profile line is past its window or a competitor is missing from the roster
- competitive-briefing — if leadership needs the euro-quantified decision on the top item
- competitor-deep-dive — if an item needs the long, sourced evidence behind a decision
- industry-newsletter — if a pattern across weeks belongs in the weekly newsletter
- meta-synthesis — after the monthly review, to find patterns across the sessions
- meta-verify — a second quality gate, before an approved note goes beyond the team
**Prompt to surface:** "Next, pick one: rank what moved (signal-monitor), rebuild a seller card (competitive-battlecard), refresh a stale profile (competitive-profile), brief leadership (competitive-briefing), build the evidence for a decision (competitor-deep-dive), feed the newsletter (industry-newsletter), or look for patterns across sessions (meta-synthesis)?"

## After weekly-competitive-updates (update delivered, edition and ledgers saved)
**Next options (not a single path — ask which applies):**
- competitive-briefing — if a decision needs the euro at risk from your pipeline
- competitor-deep-dive — if an item needs the long, sourced evidence behind a decision
- competitive-battlecard — if a move touches a live deal and the seller card needs a patch
- competitive-profile — if a profile line is past its window or a competitor is missing from the roster
- media-monitoring — if you want the pages behind these items swept on a schedule, with the fix for each drafted
- signal-monitor — if more than one thing moved and you want them ranked against this quarter's priorities
- industry-newsletter — if the same week belongs in the newsletter for GTM leaders
- meta-synthesis — after several editions, to find patterns across the sessions
**Prompt to surface:** "Next, pick one: add the euro at risk (competitive-briefing), build the evidence for a decision (competitor-deep-dive), patch a seller card (competitive-battlecard), refresh a stale profile (competitive-profile), sweep the pages on a schedule (media-monitoring), rank what moved (signal-monitor), feed the newsletter (industry-newsletter), or look for patterns across sessions (meta-synthesis)?"

## After discovery-call-scoring (review delivered)
**Next options (not a single path — ask which applies):**
- discovery-call-prep — if the next call needs a plan that starts from the habit to fix
- objection-handling — if the review found an objection that was not handled well
- deal-review — if the deal, not the skill, now needs a verdict and a next step
- writing-assistant — if the seller wants the follow-up email in their own voice
- product-marketing-context — to confirm a proposed customer phrase into the brain
**Prompt to surface:** "Next, pick one: plan the next call (discovery-call-prep), handle the objection (objection-handling), review the deal (deal-review), or write the follow-up (writing-assistant)."

## After sales-collateral (asset or win-loss read delivered)
**Next options (not a single path — ask which applies):**
- objection-handling — if the asset needs an approved answer to an objection that has none yet
- competitive-battlecard — if a rival claim in the asset needs a sourced, dated edge
- writing-assistant — if the seller wants the email that carries the asset, in their own voice
- proof-points — if a claim in the asset is a named gap that needs approved proof
- product-marketing-context — to confirm a gap the win-loss read found into the brain
**Prompt to surface:** "Next, pick one: get the objection answer (objection-handling), source the rival claim (competitive-battlecard), write the email (writing-assistant), or approve the missing proof (proof-points)."
