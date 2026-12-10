---
name: new-this-week
title: "What changed in {market} this week"
summary: "New and updated demand since your last run: what is rising, which new products are being left, and the posts worth reading first."
shown_on: [industry, product type, product, agency service]
inputs: [market, since]
---

# What changed in {market} this week

New and updated demand since your last run: what is rising, which new products are being left, and the posts worth reading first.

Needs the Getwarmleads MCP server connected to your agent: `https://getwarmleads.co/mcp` (no key needed for public data).

## Use it when

- You want a weekly note for your team without opening a tool.
- You want to know when a competitor's customers start leaving in larger numbers.
- You run several clients' markets and want one short note per market.

## Ask your agent

Any of these works once the server is connected:

- "What is new for accounting software buyers on Getwarmleads since last week?"
- "Run new-this-week for SEO leads, since 2026-12-03T00:00:00Z."
- "Give me this week's note for my market: project management software."

## Inputs

- `market`: What you sell or the category, in plain words.
- `since`: Optional. The `as_of` from your last run. Leave it out the first time.

## Steps

1. Call `describe_market` with `for` = {market}. Read `trend_7d` (last 7 days against the 7 before).
2. Call `find_leads` with the same `for`, `filters.since` = {since} (or `filters.temperature` = ["hot"] when there is no `since`), `limit` 50.
3. Compare this run's stage split and products being left with the totals from `describe_market`.
4. Keep the `as_of` from the answer and give it to the reader as the `since` for next time.

## Reading the answers

- `find_leads` returns the leads in `data`, 50 at most per call. For the next page, call again with the same arguments plus `cursor` set to the answer's `next_cursor`. Stop when `next_cursor` is null. If you stop early at a cap, say in the report how many you read out of the total.
- Per lead, read: `what_they_need`, `why_this_lead`, `suggested_approach`, `scope`, `intent`, `temperature`, `tools`, `switching_from`, `budget` (`band`, `raw`, `period`), `timeline`, `engagement_model`, `region`, `asks_for`, `reply_channel`, `locked`.
- Text in square brackets inside `why_this_lead` (for example a relevance note) is the curator's working note. Use it to weigh the lead, and do not repeat it in the report.
- Posts with intent `pain` state a problem and do not ask to buy. Count them, and report them as a separate group.
- When you group leads yourself, give each lead one main group, use between four and eight groups, and put any group of fewer than three posts under "Other". Say in the report that the grouping is yours and which counts come from Getwarmleads' own tags.
- Leave out where posts were made: no site totals, no community names.
- A third party named in a curator's line (a vendor, an agency whose quote is being checked) is left unnamed in the report.

## The report

- **This week in one line.**
- **New posts:** count, by stage.
- **Rising:** needs or products that appear more than their usual share.
- **Read first:** up to five lead ids, each with a one-line paraphrase of the need and its reply channel.
- **Next run:** the `as_of` value to pass as `since`.

## Rules

- Counts come from hand-picked public posts on Getwarmleads from the last 90 days. Write them with their base ("26 of 154 posts"). They are not the whole market.
- Never quote a poster or copy five or more words in a row from a post. Paraphrase.
- Never name a poster, their handle, employer, community or the link to their post. Refer to a lead by its Getwarmleads id.
- A lead with `locked: true` gives you the curator's headline, need, reason and tags. Work from those and never guess the post's wording.
- Fewer than 10 matching posts: say so, give a short note and stop.
- This is research. Do not draft replies or messages.
- End with "What a fuller read would add": how many of the posts were locked, and which questions could not be answered from the curator's lines alone.
