---
name: market-snapshot
title: "How {market} buyers buy"
summary: "Who is asking, what stage they are at, what they will pay, how soon, and which products they are leaving."
shown_on: [industry, product type, agency service]
inputs: [market]
---

# How {market} buyers buy

Who is asking, what stage they are at, what they will pay, how soon, and which products they are leaving.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You are entering a category and want its shape before you write a page or a pitch.
- You are preparing a board or investor update and need demand evidence with real counts.
- You sell into a category and want to know which buying stage most of the demand is at.

## Ask your agent

Any of these works once the server is connected:

- "Use Getwarmleads to show me how accounting software buyers buy."
- "Run the market snapshot for help desk software."
- "How do businesses that hire SEO agencies buy? Use Getwarmleads."

## Inputs

- `market`: What you sell or the category, in plain words. Example: "accounting software for small businesses".

## Steps

1. Call `describe_market` with `for` = {market}. If it returns `needs_clarification`, ask the reader that question with its options and stop until they answer.
2. From the answer take: the total, `by_intent`, `by_temperature`, `top_tools_left`, `trend_7d`, and the `insights` sections (drivers, money and timing, who is asking).
3. Call `find_leads` with the same `for`, `limit` 30, to read the curator's lines of the strongest matches. Use them to explain the counts, not to add new counts.
4. If one product is left far more than the others, call `competitor_displacement` for it.

## The report

- **In one paragraph:** the size of the demand and the single most useful fact.
- **Who is asking:** roles and company size, with counts.
- **Where they are in the decision:** looking, comparing, switching, ready to buy, pain point, with counts.
- **Money and timing:** how many raise price, the amounts stated, how soon they need it.
- **What they are leaving:** products and the stated reasons.
- **What this means for a seller:** three plain actions.

## Example

A real run on public data: [examples/market-snapshot-accounting.md](../examples/market-snapshot-accounting.md).

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
