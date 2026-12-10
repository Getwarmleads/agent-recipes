---
name: objections-and-blockers
title: "What stops {market} buyers"
summary: "The objections, blockers and triggers that come up before a purchase, ranked by how often they appear."
shown_on: [industry, product type]
inputs: [market]
---

# What stops {market} buyers

The objections, blockers and triggers that come up before a purchase, ranked by how often they appear.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You are writing sales answers or a pricing page and want the real objections.
- Your trials convert poorly and you want to know what buyers worry about before they choose.
- You are deciding which integration or feature to build next.

## Ask your agent

Any of these works once the server is connected:

- "What stops people from buying accounting software? Use Getwarmleads."
- "Rank the objections of CRM buyers."
- "Run objections-and-blockers for payroll software."

## Inputs

- `market`: The category, in plain words. Example: "email marketing software".

## Steps

1. Call `describe_market` with `for` = {market}. Take the `insights` drivers (price, integrations, leaving manual work, wanting reviews) and the money and timing section.
2. Call `find_leads` with the same `for`, `filters.intent` = ["comparing", "switching", "pain"], `limit` 50. Page with `next_cursor` up to 150 leads.
3. Sort each lead into one blocker: price, a missing feature, an integration, trust or support, effort to move, or something else. One lead, one main blocker.
4. Separate blockers to buying at all from reasons to leave a current product.

## Reading the answers

- `find_leads` returns the leads in `data`, 50 at most per call. For the next page, call again with the same arguments plus `cursor` set to the answer's `next_cursor`. Stop when `next_cursor` is null. If you stop early at a cap, say in the report how many you read out of the total.
- Per lead, read: `what_they_need`, `why_this_lead`, `suggested_approach`, `scope`, `intent`, `temperature`, `tools`, `switching_from`, `budget` (`band`, `raw`, `period`), `timeline`, `engagement_model`, `region`, `asks_for`, `reply_channel`, `locked`.
- Text in square brackets inside `why_this_lead` (for example a relevance note) is the curator's working note. Use it to weigh the lead, and do not repeat it in the report.
- Posts with intent `pain` state a problem and do not ask to buy. Count them, and report them as a separate group.
- When you group leads yourself, give each lead one main group, use between four and eight groups, and put any group of fewer than three posts under "Other". Say in the report that the grouping is yours and which counts come from Getwarmleads' own tags.
- Leave out where posts were made: no site totals, no community names.
- A third party named in a curator's line (a vendor, an agency whose quote is being checked) is left unnamed in the report.

## The report

- **Blockers ranked:** each with its count out of the posts read, and what would remove it.
- **Price:** how many raise it, the amounts stated, what they compare it with.
- **Triggers:** the events that start a search (a price rise, a renewal, bad support, growth).
- **Answers to prepare:** one line per blocker a seller should have ready.

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
