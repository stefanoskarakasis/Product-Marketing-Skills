---
description: Get the next line for a buyer objection, a call digest of every objection, a paste-ready email reply or an objection prep list, checked against your brain, in Slack or anywhere else
argument-hint: "<the buyer's words, or a deal plus what you want: 'digest this call', 'draft a reply', 'prep me', 'build the library from our calls', 'review the library'>"
disable-model-invocation: true
---

# /pmm-sales:handle-objection -- Objection Handling

Tells you what a buyer objection really is, gives the next line to say, a call digest, or a paste-ready email reply, and logs it so the objection library gets sharper every week. Diagnoses before it answers, never concedes in a first reply, never invents a figure or quotes a rival's price. Draft only; nothing is sent.

## Invocation

```
/pmm-sales:handle-objection They said it's too expensive, 5% is a lot
/pmm-sales:handle-objection Digest the Marlow call (transcript pasted)
/pmm-sales:handle-objection Draft a reply to this email
/pmm-sales:handle-objection Prep me for objections on Northwind
/pmm-sales:handle-objection Build the library from our last 20 calls
/pmm-sales:handle-objection Review the objection library
```

In Slack, tag Claude in a thread: "@Claude they said it's too expensive".

## Workflow

Uses the `objection-handling` skill. Loads the brain, your role and the objection library, matches a card, diagnoses the type behind the words, applies the play, proves only with sourced facts, writes the shape for your surface, runs a 13-check gate, logs the objection with a one-line receipt, proposes what other skills should learn once enough deals agree, asks who owns objection knowledge when no owner is confirmed, and logs the session. Read-only for your brain, CRM and inbox.
