# Getwarmleads agent recipes

Ready-made research tasks for your AI agent. Each recipe tells an agent how to read hand-picked buyer demand on [Getwarmleads](https://getwarmleads.co) and return a report on how a market buys: who is asking, what they need, what they are leaving, what they will pay and what stops them.

Getwarmleads holds public posts of people asking to buy, compare or switch business software, or to hire an agency or freelancer. People read and pick every post by hand. The recipes turn that into insight for one category, one product or one agency service.

## See what a deep report looks like

An agent read all 154 posts about accounting software and came back with seven findings, eight named buyer segments, a switching map, an objection library, the words buyers use, and five plays.

**[Open the full report](https://getwarmleads.github.io/agent-recipes/examples/market-intelligence-accounting/)** · [section by section](examples/market-intelligence-accounting/README.md)

[![Market intelligence on accounting software: overview and brief](examples/market-intelligence-accounting/01-overview.png)](https://getwarmleads.github.io/agent-recipes/examples/market-intelligence-accounting/)

A few of the findings:

- People leaving QuickBooks have no agreed place to go: 16 of 31 name no alternative, and no rival is named more than twice.
- The sharpest money pain is paying per company, not the price of the software.
- A group of buyers is moving away from the cloud: 9 posts want desktop software back.
- 41 posts ask for "cheap", and none names a price they would pay. They object to how pricing is structured.

| | |
| --- | --- |
| [![Buyer segments](examples/market-intelligence-accounting/03-segments.png)](examples/market-intelligence-accounting/README.md) | [![Switching map](examples/market-intelligence-accounting/04-switching-map.png)](examples/market-intelligence-accounting/README.md) |

Deep reports read the posts themselves, so they need full access. The quick recipes below work on public data with no sign-in.

## What you can ask

| Recipe | What you get |
| --- | --- |
| [How {market} buyers buy](recipes/market-snapshot.md) | Who is asking, what stage they are at, what they will pay, how soon, and which products they are leaving. |
| [Why people leave {product}](recipes/why-buyers-leave.md) | The reasons people give for leaving a product, where they go, and what they ask for next. |
| [What stops {market} buyers](recipes/objections-and-blockers.md) | The objections, blockers and triggers that come up before a purchase, ranked by how often they appear. |
| [What {market} buyers cannot find](recipes/unmet-needs.md) | Problems people describe with no product in mind: gaps a seller could fill with a feature, an offer or a piece of content. |
| [Positioning brief for {my product}](recipes/positioning-brief.md) | The buyer to speak to first, what starts their search, what they compare you with, and the claim that answers it. |
| [What {market} buyers ask before they buy](recipes/content-ideas.md) | The questions buyers ask, grouped into topics for pages, posts and answers. |
| [What businesses asking for {service} want](recipes/agency-demand-brief.md) | For agencies and freelancers: who is hiring, what they ask for, budgets, timing, and agency, freelancer or hire. |
| [What changed in {market} this week](recipes/new-this-week.md) | New and updated demand since your last run, and the posts worth reading first. |

## Three quick examples

Run on public data, with no sign-in, on 10 December 2026:

- [How accounting software buyers buy](examples/market-snapshot-accounting.md): 154 posts. 60 looking, 45 switching, 33 comparing. Price comes up in 26.
- [Why people leave QuickBooks](examples/why-buyers-leave-quickbooks.md): 26 leaving, 12 more comparing. 25 have not said where they are going.
- [What businesses asking for SEO help want](examples/agency-demand-brief-seo.md): 87 posts, 15 ready to hire, stated budgets from about €375 to $2,600 a month.

## How to use a recipe

1. **Connect the Getwarmleads MCP server to your agent.** The address is `https://getwarmleads.co/mcp`. Public data needs no key.
   - Claude Code: `claude mcp add --transport http getwarmleads https://getwarmleads.co/mcp`
   - Other agents: add a remote MCP server (streamable HTTP) with that address.
2. **Give the agent a recipe.** Paste the recipe file, or its address, and name your market. For example: "Follow this recipe for help desk software."
3. **Read the report.** Each one ends by saying what it could not answer from public data.

### As a Claude skill

Copy the folder `skills/getwarmleads-insights` into your skills folder (for Claude Code, `~/.claude/skills/`). Then ask in plain words, for example "why are people leaving HubSpot?", and the skill picks the recipe.

## What the agent can read

| Access | What a lead shows | What a report can say |
| --- | --- | --- |
| Public (no sign-in) | The curator's headline, what they need, why it is a lead, tags, age in days, and all counts | The shape of a market, with real counts |
| Full access | Also the post itself | The reasons in buyers' own reasoning, objections ranked, what nearly kept them |

Every recipe works at public access. Each report says how many posts were locked and what a fuller read would add.

## The rules

Short version, in every recipe. Full text in [RULES.md](RULES.md).

- Counts are from hand-picked posts in the last 90 days, written with their base. They are not the whole market.
- No quotes, no names, no links to the original post. Paraphrase.
- Thin evidence gets a short answer.
- Research only. The recipes never draft outreach, and Getwarmleads never posts, replies or messages for you.

## Contributing

New recipes are welcome. Keep the structure of the existing files (use it when, ask your agent, inputs, steps, the report, rules), use only the server's real tools and fields, and add a worked example from public data.

## Licence

MIT. See [LICENSE](LICENSE).
