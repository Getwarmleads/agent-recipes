---
name: content-ideas
title: "What {market} buyers ask before they buy"
summary: "The questions buyers ask, grouped into topics for pages, posts and answers."
shown_on: [industry, product type, agency service]
inputs: [market]
---

# What {market} buyers ask before they buy

The questions buyers ask, grouped into topics for pages, posts and answers.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You are planning a content calendar and want topics tied to real demand.
- You want your pages to answer the questions AI assistants are asked about your category.
- You run an agency and need topic ideas for a client's market.

## Ask your agent

Any of these works once the server is connected:

- "What should I write about to reach accounting software buyers? Use Getwarmleads."
- "Give me 15 content topics for an SEO agency, from real client asks."
- "Run content-ideas for payment processing."

## Inputs

- `market`: The category, in plain words. Example: "CRM for real estate".

## Steps

1. Call `describe_market` with `for` = {market} for the stage split and the drivers.
2. Call `find_leads` with the same `for`, `limit` 50, twice: once with `filters.intent` = ["looking"], once with ["comparing"]. Page each up to 100 leads.
3. Turn each need into the question behind it, in your own words. Merge duplicates and count them.
4. Sort the questions by stage: early (what should I use), middle (how do these differ), late (what will it cost, how do I move).

## Reading the answers

- `find_leads` returns the leads in `data`, 50 at most per call. For the next page, call again with the same arguments plus `cursor` set to the answer's `next_cursor`. Stop when `next_cursor` is null. If you stop early at a cap, say in the report how many you read out of the total.
- Per lead, read: `what_they_need`, `why_this_lead`, `suggested_approach`, `scope`, `intent`, `temperature`, `tools`, `switching_from`, `budget` (`band`, `raw`, `period`), `timeline`, `engagement_model`, `region`, `asks_for`, `reply_channel`, `locked`.
- Text in square brackets inside `why_this_lead` (for example a relevance note) is the curator's working note. Use it to weigh the lead, and do not repeat it in the report.
- Posts with intent `pain` state a problem and do not ask to buy. Count them, and report them as a separate group.
- When you group leads yourself, give each lead one main group, use between four and eight groups, and put any group of fewer than three posts under "Other". Say in the report that the grouping is yours and which counts come from Getwarmleads' own tags.
- Leave out where posts were made: no site totals, no community names.
- A third party named in a curator's line (a vendor, an agency whose quote is being checked) is left unnamed in the report.

## The report

- **Topics by stage:** each with the question, the count of posts behind it, and the page type that answers it (guide, pricing explainer, migration page, checklist).
- **The five to write first:** highest count and closest to a decision.
- **Words to use:** terms the curator's lines repeat for this market.

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
