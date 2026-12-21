---
name: market-snapshot
title: "Market snapshot: {market}"
level: free
summary: "Who is asking, what stage they are at, what they will pay, how soon, and which products they are leaving."
offered_on: [industry pages, product type pages, product pages, agency service pages]
page: https://getwarmleads.co/recipes/market-snapshot
---

<!-- Generated from src/lib/recipes/recipes.ts by `npm run recipes:build`. Edit the source, not this file. -->

# Market snapshot: {market}

Who is asking, what stage they are at, what they will pay, how soon, and which products they are leaving.

A Getwarmleads agent recipe (free). Complete on a free account (Google sign-in).
Needs the Getwarmleads MCP server connected to your agent: https://getwarmleads.co/mcp (free, with a Google sign-in).

## Steps

1. Call `describe_market` with `for` = "{market}". If it returns `needs_clarification`, ask the reader that question with its options and stop until they answer.
2. From the answer take: the total, `by_intent`, `by_temperature`, `top_tools_left`, `trend_7d`, and the `insights` sections (drivers, money and timing, who is asking). Every share in the report has this total as its base.
3. Call `read_market` with the one input that fits this market: `product` (a product name, for example "QuickBooks"), `product_type`, `category` or `service_type` (the slug in the address of its page on getwarmleads.co, for example `/type/<slug>`, or a key from `getwarmleads://enums`), `limit` 50, and follow `next_cursor` to the end. Note `total`, `in_feed` and `left_feed`, and how many leads are `locked`. Its total is larger: it counts every picked post, repeat posts and posts out of the feed too. Say both numbers once, each with what it counts, and never mix them. Read the curator's lines of the newest 50 to explain the counts, not to add new ones.
4. If one product is left far more than the others, call `competitor_displacement` for it.
5. Write the report below. End with "What the deep report adds", with the real counts.

## Reading the answers

- `read_market` and `find_leads` return at most 50 leads per call. For the next page, call again with the same arguments plus `cursor` set to the answer's `next_cursor`. Stop when `next_cursor` is null. If you stop early, say in the report how many you read out of the total.
- Per lead, read: `what_they_need`, `why_this_lead`, `suggested_approach`, `evidence_quote` (null when locked), `scope`, `intent`, `temperature`, `tools`, `switching_from`, `budget` (`band`, `raw`, `period`), `timeline`, `engagement_model`, `region`, `asks_for`, `reply_channel`, `locked`, and from read_market `in_feed` and `folded_into`. The printed text of read_market gives all of these except `scope` and `suggested_approach`, which are in its structured result and in `get_lead`.
- To say how many people, use read_market's `people` (each person and each repeated need in the feed counted once). `folded_into` names the lead a repeat post belongs to; that lead can be in another market, so never count people by dropping the folded rows. In your own groups, count rows that share one `folded_into` (and the lead it names) once.
- Text in square brackets inside `why_this_lead` (for example a relevance note) is the curator's working note. Use it to weigh the lead, and do not repeat it in the report.
- Posts with intent `pain` state a problem and do not ask to buy. Count them, and report them as a separate group.
- When you group leads yourself, give each lead one main group, use between four and eight groups, and put any group of fewer than three posts under "Other". Say in the report that the grouping is yours and which counts come from Getwarmleads' own tags.
- Leads with `in_feed` false are older than 90 days or past their date: count them in the analysis, never in the leads to act on.
- Leave out where posts were made: no site totals, no community names.
- A third party named in a curator's line (a vendor, an agency whose quote is being checked) is left unnamed in the report.

## The report

- **In one paragraph:** The size of the demand and the single most useful fact.
- **Who is asking:** Roles and company size, with counts.
- **Where they are in the decision:** Looking, comparing, switching, ready to buy, pain point, with counts.
- **Money and timing:** How many raise price, the amounts stated, how soon they need it.
- **What they are leaving:** Products and the stated reasons.
- **What this means for a seller:** Three plain actions.
- **What the deep report adds:** How many picked posts read_market holds for this market (total, in and out of the feed) and how many of the leads you read were locked; then what a full-access recipe (Market intelligence, Objection library, Pricing and packaging read) would answer that the curator's lines cannot.

## Rules

- **Say what the numbers are.** Every count comes from hand-picked public posts on Getwarmleads. Write "26 of 154 posts", never a bare percentage, and never present a count as the whole market.
- **Never quote a poster.** Do not copy a run of five or more words from anyone's post. Paraphrase. A quoted sentence can be searched to find the person.
- **Never identify a poster.** No names, handles, employers, links to the original post or community names in a report. Refer to leads by their Getwarmleads id (for example `C2-5350`).
- **Do not guess what is locked.** A lead with `locked: true` gives you the curator's headline, what they need, why it is a lead, and its tags. Work from those. Never invent the post's wording.
- **Thin evidence gets a short answer.** With fewer than 10 matching posts, say so, report what is there in a few lines and stop. Do not stretch three posts into a trend.
- **Research, not outreach.** These recipes produce insight. They do not draft replies or messages. If the reader wants to contact someone, point them to `getwarmleads://playbook` and respect each lead's `reply_channel` (`do_not_reply` means no reply).
- **Finish honestly.** End with what a fuller read would add: how many of the posts you used were locked, and which questions could not be answered from the curator's lines alone.
- **Leave out where posts were made.** No site totals and no community names in a report. A third party named in a curator's line stays unnamed.

## Use it when

- You are entering a category and want its shape before you write a page or a pitch.
- You need demand evidence with real counts for a board or investor update.
- You want to know which buying stage most of the demand in your market is at.

## Ask your agent

- "Use Getwarmleads to show me how {market} buyers buy."
- "Run the Getwarmleads market snapshot for {market}."

On the site, with a market filled in and a Copy button: https://getwarmleads.co/recipes/market-snapshot
