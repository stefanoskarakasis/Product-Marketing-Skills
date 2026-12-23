# Page Templates

## Contents
1. Choosing the type
2. VS
3. ALT-SINGLE
4. ALT-LIST
5. SWITCH
6. Shared blocks and keywords
7. What strong pages do

## 1. Choosing the type

`vs`: buyers compare you to one named rival. `alt-single`: searchers want an alternative to one rival (target their dissatisfied users). `alt-list`: searchers want a ranked field. `switch`: existing users of the rival need migration help. Search intent for each: "[you] vs [rival]", "[rival] alternative", "best [category] tools", "migrate from [rival]". Do not combine types on one page.

## 2. VS

Verdict line above the fold, then: quick fit; compare at a glance table; deep dives by category; who should choose which; pricing with units; switching block; proof; FAQ; one CTA. The verdict names a winner per buyer type, not a universal winner.

- **Quick fit:** two short lines before any table, "Choose [rival] if ..." first, then "Choose us if ...". Each names a buyer type, size or job from the brain or a sourced record.
- **Who should choose which:** the rival's half is as specific as yours. State the gap plainly ("If you need X, [rival] does it better today") and say who you are not built for. Each such line has a ledger row: a rival's strength needs an S1 or S2 source; your own "not built for" line cites your published page, or stays `[PASTE]` until the user supplies one.

## 3. ALT-SINGLE

Compact: why people look for an alternative (from `why_leaving`, sourced), what to look for, how you answer each, honest cases where the rival is still better, switching block, CTA.

## 4. ALT-LIST

Default 7 entries, max 10, identical entry template: one-line fit, best for, pros and cons (each sourced), pricing (annual-vs-annual), rating with source and date. Your own entry uses the same template, same depth, and includes a con. Order by buyer fit, and say how entries were chosen.

## 5. SWITCH

What moves (data, users, integrations), what does not, a sample import run first, time and effort estimate only if sourced, undo path, and the keep-your-current-tool (coexist) option. Name every limitation.

## 6. Shared blocks and keywords

Switch block, FAQ (real buyer questions from Section 3 and sales notes), CTA (one). `keyword-targets.md`: primary and secondary terms with intent labels; volume only from a pasted export, never estimated. `schema.json`: FAQPage and WebPage facts that exist on the page; no rating schema without a real rating. `page.md`: plain-text twin of the page for retrieval and LLM answers.

## 7. What strong pages do

Patterns read on 2026-12-23. They shape the page; they never replace the claims ledger. Another company's page is an example, not evidence about your rival.

| Pattern | Rule here | Seen in |
|---|---|---|
| Say where the rival wins | Quick fit and "who should choose which" name the rival's cases outright | PostHog guide: https://posthog.com/blog/comparison-content-guide |
| Fit before features | Buyer-type fit appears near the top | Help Scout vs Zendesk: https://www.helpscout.com/compare/zendesk |
| Recommend by team type | Verdict splits by team, with no universal winner | PostHog vs Plausible: https://posthog.com/compare/posthog-vs-plausible |
| Ship-today claims only | Roadmap items stay out of the table; a roadmap link is labelled as not yet available | PostHog guide |
| Fairness test | Before delivery ask: if the rival published this page about us, would it feel fair? Fix or cut what fails | PostHog guide |
| Open to correction | The page carries a "Spot an error?" contact; the publish checklist names who answers it; an unknown contact is `[PASTE]`, never invented | PostHog guide |
| Visible byline and date | Author and update date are on the page, not only in the files | Both pages above |
| One record, many pages | Use the same feature names across every page for one rival, so one change is found everywhere | PostHog guide |

**To add a pattern:** read the live page yourself (not a write-up about it), add one row with its URL, move the read date forward if you re-read the others, and add an eval case that fails without the rule. A pattern no eval can test stays out.

Do not copy: a closing line that says either choice is fine (it withdraws the verdict), or ratings shown only as images (keep them as text with a source and date).

