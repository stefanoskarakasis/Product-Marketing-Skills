---
description: Capture post-session learnings and compound intelligence across skills
argument-hint: "<skill name or session to learn from>"
disable-model-invocation: true
---

# /pmm-meta:capture-learnings -- Post-Session Learning

Capture patterns from a completed skill session and route them to the
correct knowledge files so intelligence compounds across every future
session.

## Invocation

```
/pmm-meta:capture-learnings Extract learnings from the last retro
/pmm-meta:capture-learnings What's been captured so far?
```

## Workflow

Uses the `meta-learn` skill. Reads the session output, identifies any
pattern that's appeared before, promotes confirmed hypotheses to rules,
and updates the shared knowledge base other skills read from.
