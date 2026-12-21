---
name: getwarmleads-insights
description: Buying-behaviour and intent research for a software category, a product or an agency service, from hand-picked public posts on Getwarmleads. Use when the user asks how buyers in a market buy, why customers leave a product, what stops buyers, what clients hiring for a service want, what buyers will pay, the words buyers use, for a content plan, or for what changed in their market this week. Needs the Getwarmleads MCP server (https://getwarmleads.co/mcp).
---

<!-- Generated from src/lib/recipes/recipes.ts by `npm run recipes:build`. Edit the source, not this file. -->

# Getwarmleads insights

Getwarmleads holds hand-picked public posts of people asking to buy, compare or switch business software, or to hire an agency. This skill turns that into a research report for one market.

## Before you start

1. Check that the Getwarmleads tools are available: `read_market`, `describe_market`, `find_leads`, `get_lead`, `competitor_displacement`. If they are not, tell the user to add the MCP server `https://getwarmleads.co/mcp` and stop.
2. The server also lists the recipes itself (`list_recipes`, `get_recipe`); the files here are the same text.

## Pick the recipe

| The user wants | Recipe | Level |
| --- | --- | --- |
| Who is asking, what stage they are at, what they will pay, how soon, and which products they are leaving. | `recipes/market-snapshot.md` | Free |
| The full picture of a market: findings, buyer segments, a switching map, objections, the words buyers use, money, whitespace and plays. | `recipes/market-intelligence.md` | Full access |
| Everything buyers say about one product: who uses it, who compares it, why they choose it, why they leave and what it is weighed against. | `recipes/product-report.md` | Full access |
| For agencies and freelancers: who is hiring, what for, for how much and how soon, and whether they ask for an agency, are open to either, or want a hire. | `recipes/hiring-demand.md` | Full access |
| Why people leave a product, where they go, what would have kept them, and how to become the place they land. | `recipes/switching-playbook.md` | Full access |
| What stops buyers in a market, the fear behind each objection, how often it comes up, and the answer that works. | `recipes/objection-library.md` | Full access |
| The words buyers use, the vendor words they never use, the questions they ask, and a content plan built on them. | `recipes/buyer-language.md` | Full access |
| Every price buyers state and what it refers to, the anchors they compare against, what they object to in pricing, and packaging ideas. | `recipes/pricing-read.md` | Full access |
| What changed in a market this week: new posts, what they ask for, what is rising, and the leads worth reading first. | `recipes/weekly-brief.md` | Full access |

Open the recipe file and follow its steps and report layout exactly. If the request fits none, start with Market snapshot and say so. Without full access, run the recipe anyway on the curator's lines and say what it could not answer.

## Rules for every report

- **Say what the numbers are.** Every count comes from hand-picked public posts on Getwarmleads. Write "26 of 154 posts", never a bare percentage, and never present a count as the whole market.
- **Never quote a poster.** Do not copy a run of five or more words from anyone's post. Paraphrase. A quoted sentence can be searched to find the person.
- **Never identify a poster.** No names, handles, employers, links to the original post or community names in a report. Refer to leads by their Getwarmleads id (for example `C2-5350`).
- **Do not guess what is locked.** A lead with `locked: true` gives you the curator's headline, what they need, why it is a lead, and its tags. Work from those. Never invent the post's wording.
- **Thin evidence gets a short answer.** With fewer than 10 matching posts, say so, report what is there in a few lines and stop. Do not stretch three posts into a trend.
- **Research, not outreach.** These recipes produce insight. They do not draft replies or messages. If the reader wants to contact someone, point them to `getwarmleads://playbook` and respect each lead's `reply_channel` (`do_not_reply` means no reply).
- **Finish honestly.** End with what a fuller read would add: how many of the posts you used were locked, and which questions could not be answered from the curator's lines alone.
- **Leave out where posts were made.** No site totals and no community names in a report. A third party named in a curator's line stays unnamed.
