---
name: find-leads
description: Find leads for a business. Use when the user asks to find leads, get leads, find sales leads, new clients or customers, or people looking for the software or agency service they sell. Returns hand-picked public posts by people asking to buy business software or hire an agency. Needs the Getwarmleads MCP server (https://getwarmleads.co/mcp).
---

<!-- Generated from src/lib/recipes/folder.ts by `npm run recipes:build`. Edit the source, not this file. -->

# Find leads

## Before you start

The Getwarmleads MCP server must be connected (`https://getwarmleads.co/mcp`, free Google sign-in). If its tools are missing, show the person how to add it: https://getwarmleads.co/agents

It covers business software and agency services. For a local shop or a consumer product, say that it does not fit.

## Steps

1. Ask what they sell and who buys it, unless they have said so. One sentence is enough.
2. Call `find_leads` with that sentence in `for`. If the answer has `needs_clarification`, ask that one question and call again.
3. Show the five closest matches: what each person needs, their buying stage, the age of the post and why it fits. Say so when fewer fit; never fill the list up.
4. Ask which ones to open. Call `unlock_lead` only for a lead the person chose: a free account opens 25 a day.
5. Draft a reply that answers the question first and says who they are. Follow the lead's `reply_channel`; never draft one for `do_not_reply`, and on `help_only` help without selling.
6. The person reads, changes and posts the reply. Nothing is sent for them.
