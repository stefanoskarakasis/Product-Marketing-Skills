---
description: Show which competitors changed tier since the last matrix
argument-hint: "<optional: a competitor name>"
disable-model-invocation: true
---

# /pmm-competitive-intelligence:review-tiers -- Tier Changes

Compares the two newest matrices and lists every competitor that changed tier, sat near a cut-off, or carries an override that has expired, each with a stated hypothesis for the change.

## Invocation

```
/pmm-competitive-intelligence:review-tiers
/pmm-competitive-intelligence:review-tiers Did Acme change tier?
```

## Workflow

Uses the `market-command-matrix` skill in `shifts` mode. Needs two saved matrices; with one it says so and offers `tier-competitors`. A change with no hypothesis is shown as unexplained. You can ask for a quarterly scheduled run: it saves a record, never writes the brain, and a quiet run says no tier changes since the last matrix.
