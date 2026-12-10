---
name: unmet-needs
title: "What {market} buyers cannot find"
summary: "Problems people describe with no product in mind: the gaps a seller could fill with a feature, an offer or a piece of content."
shown_on: [industry, product type, agency service]
inputs: [market]
---

# What {market} buyers cannot find

Problems people describe with no product in mind: the gaps a seller could fill with a feature, an offer or a piece of content.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You are choosing what to build next and want problems stated before any product is named.
- You need content topics that answer a real problem.
- You run an agency and want the problems clients describe before they know what to hire for.

## Ask your agent

Any of these works once the server is connected:

- "What problems do accounting software users describe that nobody solves? Use Getwarmleads."
- "Find unmet needs in project management software."
- "Run unmet-needs for ecommerce marketing agencies."

## Inputs

- `market`: The category, in plain words. Example: "inventory software for online sellers".

## Steps

1. Call `find_leads` with `for` = {market}, `filters.intent` = ["pain"], `limit` 50. Page with `next_cursor`.
2. Call `find_leads` again with `filters.intent` = ["looking"] and `limit` 50, and keep the leads whose need says no existing product does the job.
3. Cluster the needs into themes of three or more posts. Keep single posts in a short "one-offs" list.
4. For each theme note the size and role of who is asking, when the lead says it.

## The report

- **Themes, largest first:** a name, the count, a two-line paraphrase of the problem, who has it.
- **What exists and falls short:** products named as not solving it, when stated.
- **Ideas:** one feature or offer and one content topic per theme.
- **One-offs worth a look:** up to five.

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
