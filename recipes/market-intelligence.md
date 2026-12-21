---
name: market-intelligence
title: "Market intelligence: {market}"
level: full
summary: "The full picture of a market: findings, buyer segments, a switching map, objections, the words buyers use, money, whitespace and plays."
offered_on: [industry pages, product type pages]
page: https://getwarmleads.co/recipes/market-intelligence
---

<!-- Generated from src/lib/recipes/recipes.ts by `npm run recipes:build`. Edit the source, not this file. -->

# Market intelligence: {market}

The full picture of a market: findings, buyer segments, a switching map, objections, the words buyers use, money, whitespace and plays.

A Getwarmleads agent recipe (full access). Needs full access: it reads the posts themselves. Without it the agent works from the curator's lines and says what it could not answer.
Needs the Getwarmleads MCP server connected to your agent: https://getwarmleads.co/mcp (free, with a Google sign-in).

## Steps

1. Pull every picked lead for this market: call `read_market` with the one input that fits this market: `product` (a product name, for example "QuickBooks"), `product_type`, `category` or `service_type` (the slug in the address of its page on getwarmleads.co, for example `/type/<slug>`, or a key from `getwarmleads://enums`), `limit` 50, and follow `next_cursor` until it is null. Keep every lead, in the feed or not. Write down `total`, `in_feed`, `left_feed` and `scope.matched`. Do not stop at a cap: the report is about the complete set.
2. Code each lead, one row per lead id: who is asking (role, company size), the job they need done, the trigger (why now), the current tool and what failed, the alternatives named, the decision criteria, the fears, every price figure and what it refers to, and the urgency. Leave a code empty when the lead does not say; never guess.
3. Analyse across the coded set:
   - Group the coded leads into four to eight segments by who is asking and what job they need done; put the rest under "Outside the segments" with a count.
   - Build the switching map from the leads leaving a product (use competitor_displacement for each product left by three or more).
   - Rank triggers, objections, decision criteria and whitespace by how many leads carry each.
   - Count the buyer terms over what_they_need, why_this_lead and the post (count posts, not mentions).
   - Split the leads into the last 30 days and the 60 before to find what is rising or falling; say how far to trust each change.
   - Call read_market for two or three neighbouring markets and compare the same measures.
4. Write the report in the layout below, every count with its base ("16 of 31").
5. End with the leads to act on: up to ten lead ids, each with its `reply_channel`, leaving out `do_not_reply` and leads not in the feed.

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

- **Title:** One line naming this market and its sharpest fact.
- **One-page brief:** A paragraph a founder can forward: how many posts were read, the three facts that matter, and what to do first.
- **Findings:** Five to seven findings. Each: the finding in one sentence, the evidence with counts and their base ("16 of 31"), and the so-what for a seller.
- **Segments:** Four to eight buyer segments. Each: name, size ("14 of 154"), who they are, their situation, trigger, what they want, what they reject, price sense, urgency, how to win them, and the lead ids to work.
- **Switching map:** For each product being left: how many are leaving, the reasons with counts, the candidates they weigh, how many name no alternative, and what would have kept them. Then the flows (from → to, with counts).
- **Triggers:** What starts the search, ranked: each trigger with its count and what those buyers do next.
- **Objections:** What stops or slows a purchase: each objection with its count, the fear behind it, and the answer that works (say when the answer is inferred, since replies are not in the data).
- **Decision criteria:** The criteria buyers state, ranked with counts and a note on who weighs each most; then what actually decides, where it differs from what they ask for.
- **Language:** The terms buyers use, with how many posts use each; the vendor terms they never use; and how to phrase a page or a reply so it sounds like them. Counts only, no quotes.
- **Money:** Every price figure stated and what it refers to (with the lead id); the anchors buyers compare against; what they will pay where the data says so (and "unknown" where it does not); notes by segment.
- **Stack:** The tools named alongside, with counts and their role (already used, leaving, considered, must connect).
- **Whitespace:** Needs nobody serves well: the need, how many posts, who has it, why it is unserved, and one product or offer idea.
- **Momentum:** What is rising, falling or flat: the last 30 days against the 60 before, each with its base and how far to trust it.
- **Versus neighbours:** The same measures in two or three neighbouring markets (from read_market on each), and what sets this market apart.
- **Plays:** Three to five plays. Each: the play, for whom, its reach (counts), the asset to build, the first step this week, and the lead ids it starts with.
- **Limits:** What this sample is and is not: a hand-picked set, not every buyer; what could not be answered; how many leads were locked.
- **Leads to act on:** Up to ten lead ids worth acting on, each with its reply_channel. Leave out do_not_reply leads and leads that have left the feed (in_feed false): those are for reference only.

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

- A founder deciding which segment of a market to build for first.
- A marketer who needs positioning, page copy and a content plan grounded in real buyers.
- An investor or advisor who wants demand evidence with counts, not opinions.

## Ask your agent

- "Run the Getwarmleads market intelligence recipe for {market}."
- "Give me the full picture of {market} buyers from Getwarmleads."

On the site, with a market filled in and a Copy button: https://getwarmleads.co/recipes/market-intelligence

Worked example: https://getwarmleads.co/recipes/market-intelligence/example
