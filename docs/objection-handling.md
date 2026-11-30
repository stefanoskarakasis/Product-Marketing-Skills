# Objection handling: what to say when a buyer pushes back

`objection-handling` takes the buyer's words and gives the seller the next line. It diagnoses before it answers, never concedes in a first reply and never invents a figure or a rival's price. It reads your brain and never writes it. A pasted line is enough to start.

## Use it when

- A buyer said it is too expensive, or pushed back in a call, email or Slack thread.
- You want every objection from a call, with timestamps.
- You want a paste-ready reply to an email, or to rehearse before a call.
- You want one objection library the team improves from real calls.

Do not use it to judge a whole deal (`deal-review`), to answer a named rival's claims (`competitive-battlecard`) or to write an email from scratch (`writing-assistant`).

## Set it up

1. Install `product-marketing-context` and `pmm-sales`, then build your brain.
2. Run `/pmm-sales:handle-objection They said it's too expensive` with the buyer's real words.
3. Name the owner of objection knowledge. The owner decides whether Claude may read call recordings and CRM outcomes. Until then it uses only what you paste.
4. Give sellers the [seller card](../pmm-sales/skills/objection-handling/references/seller-card.md).

Recorder and CRM connectors are optional. See [Connect your tools](connect-your-tools.md).

## What you get back

In Slack, about 100 words: the type of objection behind the words, the line to say and a question to ask. Facts come from your approved metrics, quotes and the buyer's own numbers. A gap reads "unverified" or becomes a question. Nothing is sent to the buyer.

## How it learns

Each run is logged with the buyer's exact words. A pattern proposes a change to your brain or another skill only after enough distinct deals agree, and the owner approves it. Rates stay hidden until CRM outcomes are approved.

## Not yet proven live

The skill's instructions and test cases exist; the test cases have not been run. Check the first answers against your own judgement before sellers rely on them.
