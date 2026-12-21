# Install the Getwarmleads MCP server

Getwarmleads is a remote MCP server at `https://getwarmleads.co/mcp` (Streamable HTTP). It gives your AI agent hand-picked public posts, from Reddit, LinkedIn, X, Hacker News and Bluesky, of people asking to buy software or hire an agency. There is nothing to download and no key to paste.

Two steps in every app: add the server, then sign in with Google when the app opens the browser, and choose Allow. New here? Connecting creates your free account. The sign-in is free. Until it is done every request answers 401; that is expected, not a fault.

## Claude Code

```
claude mcp add --transport http getwarmleads https://getwarmleads.co/mcp
```

Then type `/mcp`, choose getwarmleads and Authenticate.

## Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project), then open Cursor's MCP settings and sign in:

```json
{
  "mcpServers": {
    "getwarmleads": {
      "url": "https://getwarmleads.co/mcp"
    }
  }
}
```

## Cline

Not tested yet. Add this to Cline's MCP settings, then choose Authorize OAuth:

```json
{
  "mcpServers": {
    "getwarmleads": {
      "type": "streamableHttp",
      "url": "https://getwarmleads.co/mcp",
      "disabled": false
    }
  }
}
```

The Cline command line signs in through an address on your own computer, which we accept. The VS Code extension signs in through a `vscode://` address, which we do not accept yet, so there the sign-in page will say the app is not supported.

## Check that it works

Ask: "Find people who asked for a CRM this week." The agent should call `find_leads` and answer with leads. Help: https://getwarmleads.co/agents
