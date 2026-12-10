---
name: positioning-brief
title: "Positioning brief for {my_product}"
summary: "How to describe your product to the buyers who are asking right now: the trigger, the comparison they make, and the claim that answers it."
shown_on: [product, product type]
inputs: [my_product, competitors]
---

# Positioning brief for {my_product}

How to describe your product to the buyers who are asking right now: the trigger, the comparison they make, and the claim that answers it.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You are rewriting a home page or a sales deck.
- You are launching and need to choose which buyer to speak to first.
- You want to check your message against what buyers actually ask for.

## Ask your agent

Any of these works once the server is connected:

- "I sell invoicing software for freelancers. Build my positioning brief from Getwarmleads."
- "Positioning brief for a help desk tool that competes with Zendesk and Intercom."
- "Who should I speak to first? I sell payroll for small US restaurants."

## Inputs

- `my_product`: What you sell, in one or two sentences.
- `competitors`: Optional. Up to three products you are compared with.

## Steps

1. Call `describe_market` with `for` = {my_product}. Resolve any `needs_clarification` with the reader first.
2. Call `find_leads` with the same `for`, `limit` 50, `explain` true. Read `match.reasons` to see why each lead fits.
3. For each competitor given, or for the top two in `top_tools_left`, call `competitor_displacement`.
4. Pick the largest group that is both a good fit and close to a decision (comparing, switching, ready to buy).

## The report

- **The buyer to speak to first:** role, size, stage, and the count behind the choice.
- **What starts their search:** the triggers, with counts.
- **What they compare you with:** products named, and the reason each is left.
- **The claim to lead with:** one sentence, and the two proof points buyers ask for most.
- **What not to say:** claims the evidence does not support.

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
