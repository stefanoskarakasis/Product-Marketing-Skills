---
description: Build a political stakeholder map for a launch or GTM initiative
argument-hint: "<initiative name or one-line description>"
disable-model-invocation: true
---

# /pmm-execution:map-stakeholders -- Stakeholder Map

Build a political stakeholder map that identifies who can champion, who
can block, and what to say to each person before a launch or initiative
moves forward.

## Invocation

```
/pmm-execution:map-stakeholders SSO launch for enterprise customers
/pmm-execution:map-stakeholders Q3 pricing change rollout
```

## Workflow

Uses the `stakeholder-maps` skill. Runs intake on the initiative, maps
each stakeholder by power and interest, assigns a political role
(champion, blocker, frozen, gatekeeper), and produces a communication
plan with a specific message for each high-priority stakeholder.
