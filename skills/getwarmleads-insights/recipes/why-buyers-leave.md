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

1. Call `competitor_displacement` with `tool` = {product}. Take `leaving`, the hot / warm / cold split, `comparing`, `top_destinations`, `top_triggers`, `trend_7d` and `lead_ids`.
2. Call `find_leads` with `filters.switching_from` = [{product}] and `limit` 50. Follow `next_cursor` until you have every lead or 150 of them.
3. Group the leads by the reason for leaving. Use `top_triggers` first; for leads with no trigger, read the curator's need and reason and assign the closest group or "not stated".
4. Note what each group asks for in the replacement.

## The report

- **In one paragraph:** how many are leaving, how many more are comparing, and the main reason.
- **Reasons for leaving, ranked:** each with its count and a one-line paraphrase of what those people need.
- **Where they go:** destinations named, with counts, and how many name none.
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
