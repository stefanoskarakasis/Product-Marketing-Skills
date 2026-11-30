---
description: Generate 3-5 divergent positioning angles anchored to your named alternatives
argument-hint: "<product/segment, optionally with named alternatives already confirmed>"
disable-model-invocation: true
---

# /pmm-growth:explore-positioning-angles -- Positioning Ideas

Generate 3-5 divergent, ungated positioning angle options for $ARGUMENTS,
each anchored to a specific named alternative from brain Section 3 and
the unclaimed territory it opens. Needs 3+ named alternatives
including status quo; if the brain has none, it asks you for them (tagged
user-stated) instead of stopping.

## Invocation

/pmm-growth:explore-positioning-angles [product or segment]
/pmm-growth:explore-positioning-angles our automations feature

## Workflow

Uses the `positioning-ideas` skill. Runs the full flow: confirm segment
(pulled from a recent `beachhead-segment`/`buyer-personas` session if one
exists) → map unclaimed territory per alternative → generate options →
check for real divergence, flagging near-duplicates → Learning Close.

Output is disposable brainstorm breadth, not shippable copy — the
strongest option still needs `positioning-messaging` BUILD mode's
7-point gate before it becomes real positioning.
