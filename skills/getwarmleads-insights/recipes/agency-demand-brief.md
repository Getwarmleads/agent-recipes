---
name: agency-demand-brief
title: "What businesses asking for {service} want"
summary: "For agencies and freelancers: who is hiring, what they ask for, their budgets, how soon, and whether they want an agency, a freelancer or a hire."
shown_on: [agency service]
inputs: [service]
---

# What businesses asking for {service} want

For agencies and freelancers: who is hiring, what they ask for, their budgets, how soon, and whether they want an agency, a freelancer or a hire.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You are setting your packages and prices and want to see what clients state as budgets.
- You are choosing a niche and want to know who is hiring for a service.
- You are preparing a pitch and want the outcomes clients ask for.

## Ask your agent

Any of these works once the server is connected:

- "Use Getwarmleads to show me what businesses asking for SEO help want."
- "What do clients hiring a paid ads agency budget, and how soon do they need it?"
- "Run the agency demand brief for web design."

## Inputs

- `service`: The service you sell. Example: "SEO", "paid ads management", "Shopify development".

## Steps

1. Call `describe_market` with `for` = {service} and `lead_type` = "agency_service". Take the stage split, budget bands, engagement type, timing and who is asking.
2. Call `find_leads` with the same `for`, `lead_type` "agency_service", `limit` 50. Page with `next_cursor`.
3. Count `asks_for` across the leads: agency, freelancer, either, or a hire. Leave leads with no value out of that count and say how many.
4. Group the needs into the outcomes clients ask for.

## The report

- **In one paragraph:** how many are asking and what most of them want.
- **Who is hiring:** roles and business types, with counts.
- **What they ask for:** outcomes, ranked.
- **Budgets and terms:** bands, amounts as stated, retainer or one-off, timing.
- **Agency, freelancer or hire:** the split.
- **How to package it:** two offers that fit the evidence.

## Example

A real run on public data: [examples/agency-demand-brief-seo.md](../examples/agency-demand-brief-seo.md).

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
