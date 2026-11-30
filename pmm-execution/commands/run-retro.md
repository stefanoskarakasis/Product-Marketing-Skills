---
description: Facilitate a post-launch or sprint retrospective anchored to OKRs
argument-hint: "<cycle or launch name>"
disable-model-invocation: true
---

# /pmm-execution:run-retro -- GTM Retrospective

Run a structured retrospective for a completed launch or sprint,
anchored to the OKRs it was meant to move — not a general discussion.

## Invocation

```
/pmm-execution:run-retro Q2 SSO launch
/pmm-execution:run-retro Sprint 14
```

## Workflow

Uses the `retro` skill. Establishes the outcome anchor (what the cycle
was meant to achieve), collects and themes feedback, traces each theme
to a structural root cause, and produces a maximum of 3 OKR-linked
action items with a single named owner each.
