---
description: Track up to five competitors with dated, sourced profiles
argument-hint: "<optional: a competitor, 'setup', 'status', 'review', or a question about a competitor>"
disable-model-invocation: true
---

# /pmm-competitive-intelligence:track-competitors -- Competitive Profile

Confirms the market you play in, fixes a roster of five competitors from brain Section 3, builds a dated and sourced profile for each, and shows what is stale. Saves records to `/context/competitor-profiles/` and, if you confirm, appends a roster note to brain Section 3. Given a question about a named competitor, it answers from every CI record you hold, then deal data, then the public web, with dated sources (the same answer a teammate gets by tagging Claude in Slack).

## Invocation

```
/pmm-competitive-intelligence:track-competitors Set up my competitive profiles
/pmm-competitive-intelligence:track-competitors Who are my five key competitors, and what's stale?
/pmm-competitive-intelligence:track-competitors Review the proposed brain note
/pmm-competitive-intelligence:track-competitors What do we say against Stripe on pricing?
/pmm-competitive-intelligence:track-competitors Update the profile: Stripe cut its entry plan to $19 per seat
```

## Workflow

Uses the `competitive-profile` skill. Loads the brain (or asks five quick questions), picks the mode, checks your own side against the market, builds or refreshes profiles with evidence tags and dates, runs an 8-check gate, saves the records, offers a brain note for you to confirm, proposes a weekly scheduled refresh once, and logs the session. Given a question, it runs in `ask` mode instead: it reads every CI record for the competitor, goes on to deal data and the public web only if it must, answers briefly with sources, and logs anything it could not answer.
