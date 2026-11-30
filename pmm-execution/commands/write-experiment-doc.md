---
description: Build, audit, or score a growth experiment document
argument-hint: "<experiment idea or hypothesis>"
disable-model-invocation: true
---

# /pmm-execution:write-experiment-doc -- Experiment Doc

Build a rigorous growth experiment document, or pressure-test one you
already have, using ICE scoring and proven growth frameworks.

## Invocation

```
/pmm-execution:write-experiment-doc Test a shorter signup form
/pmm-execution:write-experiment-doc Does adding social proof to pricing make sense to
test?
```

## Workflow

Uses the `experiment-doc` skill. Scores the experiment idea, enforces
named stakeholders and guardrail metrics, and only produces a full
document once the idea clears a minimum rigor bar.
