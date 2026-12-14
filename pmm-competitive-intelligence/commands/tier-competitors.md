---
description: Score every competitor on mindshare and resources and assign each a tier
argument-hint: "<survey results (paste or file), or 'override [competitor]'>"
disable-model-invocation: true
---

# /pmm-competitive-intelligence:tier-competitors -- Market Command Matrix

Scores each competitor on how often buyers think of them and how much they can invest in your market, then places each in a tier: All Out Attack, Monitor, Harvest or Ignore. The tier says how much effort a competitor earns. Saves the matrix to `/context/market-matrix/` and, if you confirm, appends one block to brain Section 3.

## Invocation

```
/pmm-competitive-intelligence:tier-competitors Here are 120 survey responses [paste or file]
/pmm-competitive-intelligence:tier-competitors Override Acme to All Out Attack, they are in 40% of our deals
/pmm-competitive-intelligence:tier-competitors Tier my competitors
```

## Workflow

Uses the `market-command-matrix` skill in `build` mode (or `override`). Needs survey results; with none it drafts the survey instead and stops. Below your sample floor it saves a held record with no tiers. Resource scores come from sources named in the run or are marked as your own judgment. Weights and cut-offs are shown every time. Nothing is sent, and the brain changes only on your yes.
