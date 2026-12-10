---
name: getwarmleads-insights
description: Buying-behaviour and intent research for a software category, a product or an agency service, from hand-picked public posts on Getwarmleads. Use when the user asks how buyers in a market buy, why customers leave a product, what stops buyers, what clients asking for a service want, for a positioning brief, for content topics from real buyer questions, or for what changed in their market this week. Needs the Getwarmleads MCP server (https://getwarmleads.co/mcp).
---

# Getwarmleads insights

Getwarmleads holds hand-picked public posts of people asking to buy, compare or switch business software, or to hire an agency or freelancer. This skill turns that into a research report for one market.

## Before you start

1. Check that the Getwarmleads tools are available: `describe_market`, `find_leads`, `get_lead`, `competitor_displacement`. If they are not, tell the user to add the MCP server `https://getwarmleads.co/mcp` and stop.
2. Read `getwarmleads://guide` once for the fields of a lead.

## Pick the recipe

| The user wants | Recipe |
| --- | --- |
| The shape of a market: who, stage, money, timing | `recipes/market-snapshot.md` |
| Why customers leave a named product | `recipes/why-buyers-leave.md` |
| Objections and what stops a purchase | `recipes/objections-and-blockers.md` |
| Problems nobody solves yet | `recipes/unmet-needs.md` |
| How to describe their own product | `recipes/positioning-brief.md` |
| Content topics from real buyer questions | `recipes/content-ideas.md` |
| What clients asking for an agency service want | `recipes/agency-demand-brief.md` |
| What is new since last time | `recipes/new-this-week.md` |

Open the recipe file and follow its steps and report format exactly. If the request fits none, start with the market snapshot and say so.

## Rules for every report

- Counts come from hand-picked posts from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages. For outreach, point the user to `getwarmleads://playbook` and respect each lead's `reply_channel`.
- End with "What a fuller read would add": how many posts were locked and which questions the curator's lines could not answer.
- Leave out where posts were made: no site totals, no community names. A third party named in a curator's line stays unnamed.
- `find_leads` pages with `cursor` (pass the previous answer's `next_cursor`); the leads are in `data`.
