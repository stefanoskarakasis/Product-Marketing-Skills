---
description: Run a pre-mortem risk analysis on a strategic project before it ships
argument-hint: "<project or launch name>"
disable-model-invocation: true
---

# /pmm-execution:run-pre-mortem -- Pre-Mortem

Run a cross-functional pre-mortem on a project before it launches —
imagining it has already failed, then working backward to find the real
risks before they happen.

## Invocation

```
/pmm-execution:run-pre-mortem New pricing tier launch
/pmm-execution:run-pre-mortem Enterprise SSO rollout
```

## Workflow

Uses the `pre-mortem` skill. Facilitates the "imagine it failed"
exercise across functions, categorizes the risks that surface, and
produces a mitigation plan for the highest-severity ones.
