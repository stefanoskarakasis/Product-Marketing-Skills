---
description: Draft the buyer survey and distribution brief that feed the matrix
argument-hint: "<your market in a phrase, and the competitors to include>"
disable-model-invocation: true
---

# /pmm-competitive-intelligence:draft-survey -- Global Sweep Survey

Drafts the five-question buyer survey behind the Market Command Matrix, with the respondent mix, the anonymity rules and a distribution brief. You collect the answers; this only drafts.

## Invocation

```
/pmm-competitive-intelligence:draft-survey Invoicing software for EU mid-market, competitors Acme, Globex, Initech
/pmm-competitive-intelligence:draft-survey
```

## Workflow

Uses the `market-command-matrix` skill in `survey` mode. Fills the questions with your category and competitor list, keeps the unaided question first, lists where respondents can come from and how biased each source is, and asks which sample floor results will be held to. Nothing is sent, posted or collected. Bring the results back to `/pmm-competitive-intelligence:tier-competitors`.
