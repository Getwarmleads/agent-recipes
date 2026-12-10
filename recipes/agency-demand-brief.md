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
3. Count `asks_for` across the leads: `agency`, `freelancer`, `agency_or_freelancer`, `hire`. Leave leads with no value out of that count and say how many.
4. Read every `budget.raw`. For each stated figure say whether it is a budget offered, a quote being checked or what they pay now, when the curator's lines make that clear. Bands `none` and `unspecified` mean no figure was given.
5. Group the needs into the outcomes clients ask for, one main outcome per lead.
6. Group the businesses by type from `what_they_need` and `scope`, and count those that state none.

## Reading the answers

- `find_leads` returns the leads in `data`, 50 at most per call. For the next page, call again with the same arguments plus `cursor` set to the answer's `next_cursor`. Stop when `next_cursor` is null. If you stop early at a cap, say in the report how many you read out of the total.
- Per lead, read: `what_they_need`, `why_this_lead`, `suggested_approach`, `scope`, `intent`, `temperature`, `tools`, `switching_from`, `budget` (`band`, `raw`, `period`), `timeline`, `engagement_model`, `region`, `asks_for`, `reply_channel`, `locked`.
- Text in square brackets inside `why_this_lead` (for example a relevance note) is the curator's working note. Use it to weigh the lead, and do not repeat it in the report.
- Posts with intent `pain` state a problem and do not ask to buy. Count them, and report them as a separate group.
- When you group leads yourself, give each lead one main group, use between four and eight groups, and put any group of fewer than three posts under "Other". Say in the report that the grouping is yours and which counts come from Getwarmleads' own tags.
- Leave out where posts were made: no site totals, no community names.
- A third party named in a curator's line (a vendor, an agency whose quote is being checked) is left unnamed in the report.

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
