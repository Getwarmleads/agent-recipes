---
name: why-buyers-leave
title: "Why people leave {product}"
summary: "The reasons people give for leaving a product, where they go, and what they ask for next."
shown_on: [product]
inputs: [product]
---

# Why people leave {product}

The reasons people give for leaving a product, where they go, and what they ask for next.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You compete with a product and want the reasons its customers leave, in order.
- You sell or implement a product and want to know what makes customers walk away.
- You are writing a migration page and need the real triggers.

## Ask your agent

Any of these works once the server is connected:

- "Use Getwarmleads to tell me why people are leaving QuickBooks."
- "Who is leaving HubSpot, why now, and where do they go?"
- "Run why-buyers-leave for Shopify."

## Inputs

- `product`: The product people are leaving. Example: "QuickBooks".

## Steps

1. Call `competitor_displacement` with `tool` = {product}. Take `leaving`, the hot / warm / cold split, `comparing`, `top_destinations`, `top_triggers` and `trend_7d`.
2. Call `find_leads` with `filters.switching_from` = [{product}] and `limit` 50. Follow `next_cursor` until you have every lead or 150 of them.
3. Group the leads by the reason for leaving, from `what_they_need`, `why_this_lead` and `suggested_approach`. A lead carries no trigger field: use `top_triggers` only as a cross-check, and say when your count differs from it.
4. Count the products people are weighing from each lead's `tools`, leaving out {product} and its own add-ons and any tool named only as something they already use. Call them candidates. Only `top_destinations` counts as a destination.
5. Call `find_leads` with `filters.tool` = [{product}] and `filters.intent` = ["comparing"] to read the people still comparing it, and report them as their own short section.
6. Set aside leads that want to keep {product} and add to it. Report them as "staying and adding", not as leaving.
7. Note what each group asks for in the replacement.

## Reading the answers

- `find_leads` returns the leads in `data`, 50 at most per call. For the next page, call again with the same arguments plus `cursor` set to the answer's `next_cursor`. Stop when `next_cursor` is null. If you stop early at a cap, say in the report how many you read out of the total.
- Per lead, read: `what_they_need`, `why_this_lead`, `suggested_approach`, `scope`, `intent`, `temperature`, `tools`, `switching_from`, `budget` (`band`, `raw`, `period`), `timeline`, `engagement_model`, `region`, `asks_for`, `reply_channel`, `locked`.
- Text in square brackets inside `why_this_lead` (for example a relevance note) is the curator's working note. Use it to weigh the lead, and do not repeat it in the report.
- Posts with intent `pain` state a problem and do not ask to buy. Count them, and report them as a separate group.
- When you group leads yourself, give each lead one main group, use between four and eight groups, and put any group of fewer than three posts under "Other". Say in the report that the grouping is yours and which counts come from Getwarmleads' own tags.
- Leave out where posts were made: no site totals, no community names.
- A third party named in a curator's line (a vendor, an agency whose quote is being checked) is left unnamed in the report.

## The report

- **In one paragraph:** how many are leaving, how many more are comparing, and the main reason.
- **Reasons for leaving, ranked:** each with its count and a one-line paraphrase of what those people need.
- **Where they go:** destinations, then candidates being weighed, with counts, and how many name none.
- **Still comparing:** how many, and what they are weighing it against.
- **What they want next:** the requirements that recur.
- **If you compete with {product}:** what to lead with. **If you sell {product}:** what to fix or say first.

## Example

A real run on public data: [examples/why-buyers-leave-quickbooks.md](../examples/why-buyers-leave-quickbooks.md).

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
