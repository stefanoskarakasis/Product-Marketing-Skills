---
description: Score and select a GTM motion stack against real deal economics
argument-hint: "<segment or initiative, ACV/deal size, sales-cycle length>"
disable-model-invocation: true
---

# /pmm-go-to-market:choose-gtm-motion -- GTM Motions

Score the 7 acquisition motions (Inbound, Outbound, Paid Digital,
Community, Partner, ABM, PLG) against your ICP's deal economics, apply
blocking gates, and select a stack — one primary motion, at most one
secondary, with named rejection reasons for the rest.

## Invocation

```
/pmm-go-to-market:choose-gtm-motion Mid-market fintech segment, ~$8K ACV, 45-day sales cycle
/pmm-go-to-market:choose-gtm-motion Should we go PLG or sales-led for this launch?
```

## Workflow

Uses the `gtm-motions` skill. Loads brain context and any confirmed
beachhead, scores all 7 motions on deal-economics fit, buyer
reachability, team/tool readiness, and time-to-signal, applies hard
gates (ACV floors, self-serve capability, team capacity), then outputs
a motion stack with a 90-day activation plan and numeric kill criteria.
Feeds directly into `go-to-market-strategy`'s Channel Strategy section.
