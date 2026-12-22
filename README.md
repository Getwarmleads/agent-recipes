# Getwarmleads: leads MCP server and agent skill

![Getwarmleads: hand-picked leads for your AI agent](https://github.com/user-attachments/assets/67343390-5561-47be-bfda-9ce3ace831e2)

Find leads for your business from Claude, ChatGPT, Cursor or any agent that speaks MCP. Say what you sell, and your agent gets hand-picked public posts, from Reddit, LinkedIn, X, Hacker News and Bluesky, by people asking to buy, compare or switch software, or to hire an agency.

```
claude mcp add --transport http getwarmleads https://getwarmleads.co/mcp
```

Then ask: "Find leads for my SEO agency. We work with restaurants."

- **Address:** `https://getwarmleads.co/mcp` (Streamable HTTP, free Google sign-in). New here? Connecting creates your free account.
- **Free:** 25 leads opened in full each day. An opened lead has the post, who wrote it and the link.
- **Other apps:** [llms-install.md](llms-install.md) · **What it is:** [getwarmleads.co/leads-agent](https://getwarmleads.co/leads-agent)
- **Skill:** [find-leads](skills/find-leads/SKILL.md) takes your agent from "who needs this?" to a reply you can edit. It never posts or sends anything.

| | |
| --- | --- |
| ![The Getwarmleads page for agents, with the MCP address to copy](https://github.com/user-attachments/assets/0806cb8d-0746-412f-a576-772a2a7da61c) | ![A market page on Getwarmleads: how many people are looking for a CRM, their buying stage and what they are leaving](https://github.com/user-attachments/assets/7884470c-ca34-478a-ace7-1dd7bd3734d5) |
| ![An agent running find_leads: five CRM leads, each with the need, the reason and how to reply](https://github.com/user-attachments/assets/36c53192-ece4-46df-959c-a52f20cae90f) | ![An agent running describe_market: buying stages, tools people leave and what drives them](https://github.com/user-attachments/assets/75501607-1c40-4f5a-a50e-9cd4b114d63a) |

https://github.com/user-attachments/assets/d4b351a3-941c-4690-a9e1-a7ac4c1053d2

This repo also holds the agent recipes: ready-made research tasks for your AI agent. Each recipe tells an agent how to read the hand-picked buyer posts on [Getwarmleads](https://getwarmleads.co) for one market and write a report on how that market buys: who is asking, why now, what they are leaving, what stops them and what they will pay.

Getwarmleads holds public posts of people asking to buy, compare or switch business software, or to hire an agency. Every post is picked one by one, with AI doing part of the reading. The recipes turn that into research for one category, one product or one agency service.

**Start on the site: [getwarmleads.co/recipes](https://getwarmleads.co/recipes).** Every recipe has its own page with the text to copy once you log in (free), a field that fills in your market, and the markets where it is offered most. Market pages on the site offer the recipes that fit them, with their own numbers.

## See what a deep report looks like

An agent read all 154 posts about accounting software and came back with seven findings, eight named buyer segments, a switching map, an objection library, the words buyers use, and five plays.

**[Open the example report on getwarmleads.co](https://getwarmleads.co/recipes/market-intelligence/example)** (every lead linked) · [the same report hosted here](https://getwarmleads.github.io/agent-recipes/examples/market-intelligence-accounting/) · [section by section](examples/market-intelligence-accounting/README.md)

[![Market intelligence on accounting software: overview and brief](examples/market-intelligence-accounting/01-overview.png)](https://getwarmleads.co/recipes/market-intelligence/example)

A few of the findings:

- People leaving QuickBooks have no agreed place to go: 16 of 31 name no alternative, and no rival is named more than twice.
- The sharpest money pain is paying per company, not the price of the software.
- A group of buyers is moving away from the cloud: 9 posts want desktop software back.
- 41 posts ask for "cheap", and none names a price they would pay. They object to how pricing is structured.

| | |
| --- | --- |
| [![Buyer segments](examples/market-intelligence-accounting/03-segments.png)](examples/market-intelligence-accounting/README.md) | [![Switching map](examples/market-intelligence-accounting/04-switching-map.png)](examples/market-intelligence-accounting/README.md) |

## The recipes

All nine are free to run once you sign in with Google. Market snapshot is complete on a free account; the other eight read the posts themselves and are complete with full access. Without it a deep recipe still runs on the curator's lines and says what it could not answer.

<!-- RECIPES:START -->
| Recipe | What you get | Level | Offered on |
| --- | --- | --- | --- |
| [Market snapshot](https://getwarmleads.co/recipes/market-snapshot) ([file](recipes/market-snapshot.md)) | Who is asking, what stage they are at, what they will pay, how soon, and which products they are leaving. | Free | every market page |
| [Market intelligence](https://getwarmleads.co/recipes/market-intelligence) ([file](recipes/market-intelligence.md)) | The full picture of a market: findings, buyer segments, a switching map, objections, the words buyers use, money, whitespace and plays. | Full access | industry pages, product type pages |
| [Product report](https://getwarmleads.co/recipes/product-report) ([file](recipes/product-report.md)) | Everything buyers say about one product: who uses it, who compares it, why they choose it, why they leave and what it is weighed against. | Full access | product pages |
| [Hiring demand](https://getwarmleads.co/recipes/hiring-demand) ([file](recipes/hiring-demand.md)) | For agencies and freelancers: who is hiring, what for, for how much and how soon, and whether they ask for an agency, are open to either, or want a hire. | Full access | agency service pages |
| [Switching playbook](https://getwarmleads.co/recipes/switching-playbook) ([file](recipes/switching-playbook.md)) | Why people leave a product, where they go, what would have kept them, and how to become the place they land. | Full access | product pages |
| [Objection library](https://getwarmleads.co/recipes/objection-library) ([file](recipes/objection-library.md)) | What stops buyers in a market, the fear behind each objection, how often it comes up, and the answer that works. | Full access | industry pages, product type pages, agency service pages |
| [Buyer language and content plan](https://getwarmleads.co/recipes/buyer-language) ([file](recipes/buyer-language.md)) | The words buyers use, the vendor words they never use, the questions they ask, and a content plan built on them. | Full access | industry pages, product type pages, agency service pages |
| [Pricing and packaging read](https://getwarmleads.co/recipes/pricing-read) ([file](recipes/pricing-read.md)) | Every price buyers state and what it refers to, the anchors they compare against, what they object to in pricing, and packaging ideas. | Full access | industry pages, product type pages, agency service pages |
| [Weekly brief](https://getwarmleads.co/recipes/weekly-brief) ([file](recipes/weekly-brief.md)) | What changed in a market this week: new posts, what they ask for, what is rising, and the leads worth reading first. | Full access | every market page |
<!-- RECIPES:END -->

"Complete" means every picked post a market holds, across every sub-category, including posts older than 90 days that have left the lists; never the posts the curator read and turned down. The MCP tool `read_market` returns exactly that, page by page.

## Three quick examples

Run on the curator's lines only, on 10 December 2026 (with earlier versions of the recipes):

- [How accounting software buyers buy](examples/market-snapshot-accounting.md): 154 posts. 60 looking, 45 switching, 33 comparing. Price comes up in 26.
- [Why people leave QuickBooks](examples/why-buyers-leave-quickbooks.md): 26 leaving, 12 more comparing. 25 have not said where they are going.
- [What businesses asking for SEO help want](examples/agency-demand-brief-seo.md): 87 posts, 15 ready to hire, stated budgets from about €375 to $2,600 a month.

## How to use a recipe

1. **Connect your agent to the Getwarmleads MCP server** at `https://getwarmleads.co/mcp` and sign in free with Google when your app asks. Setup for each agent: [getwarmleads.co/agents](https://getwarmleads.co/agents).
   - Claude Code: `claude mcp add --transport http getwarmleads https://getwarmleads.co/mcp`
   - Other agents: add a remote MCP server (streamable HTTP) with that address.
2. **Ask in plain words, or paste the recipe.** The server lists the recipes to your agent itself (`list_recipes`, `get_recipe`, and one prompt per recipe), so "why are people leaving QuickBooks?" is enough. Or copy a recipe from [its page](https://getwarmleads.co/recipes) with your market filled in.
3. **Read the report.** It paraphrases, never quotes, and ends with the leads to act on and what it could not answer.

### As a Claude Code plugin

One install brings the MCP server and the skill:

```
/plugin marketplace add Getwarmleads/agent-recipes
/plugin install getwarmleads@getwarmleads-plugins
```

### As a Claude skill only

Copy the folder `skills/getwarmleads-insights` into your skills folder (for Claude Code, `~/.claude/skills/`) and add the MCP server as in step 1. Then ask in plain words and the skill picks the recipe.

## What the agent can read

| Access | What a lead shows | What a report can say |
| --- | --- | --- |
| Free account (Google sign-in) | The curator's headline, what they need, why it is a lead, tags, age in days, and all counts | The shape of a market, with real counts |
| Full access | Also the post itself | The reasons in buyers' own reasoning, objections ranked, what nearly kept them |

## The rules

Short version, in every recipe. Full text in [RULES.md](RULES.md).

- Counts are from hand-picked posts, written with their base. They are not the whole market.
- No quotes, no names, no links to the original post. Paraphrase.
- Thin evidence gets a short answer.
- Research only. The recipes never draft outreach, and Getwarmleads never posts, replies or messages for you.

## Contributing

The recipe files and the skill are generated from the Getwarmleads site's source, so the site, the MCP server and this folder always say the same thing. Suggestions are welcome as issues.

## Licence

MIT. See [LICENSE](LICENSE).
