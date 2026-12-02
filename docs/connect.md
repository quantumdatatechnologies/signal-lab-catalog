# Connect Signal Lab to your AI assistant

[← Back to the README](../README.md)

## Connect the MCP server

[![Signal Lab MCP connector](https://glama.ai/mcp/connectors/io.github.QDThead/signal-lab/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.QDThead/signal-lab)

Endpoint: `https://signal-lab.qdt.ai/api/mcp` (streamable HTTP, **no authentication**, 27 read-only tools).

**Claude Code**
```bash
claude mcp add --transport http signal-lab https://signal-lab.qdt.ai/api/mcp
```

**Claude Desktop / Claude.ai**: Settings → Connectors → add a custom connector with the URL above.

**Cursor**: add to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project):
```json
{ "mcpServers": { "signal-lab": { "url": "https://signal-lab.qdt.ai/api/mcp" } } }
```

**Other MCP clients**: point any client that supports streamable HTTP at the URL. No API key or header is needed.

The same server config is in [`.mcp.json`](../.mcp.json) at the repo root (Open Plugins layout), so plugin directories and clients that read it can set Signal Lab up from this repo.

Useful first calls: `list_filters` (valid filter values), `search_catalog`, `get_entry`, `compare_entries`, `export_catalog`, `whats_new`. See the [examples](../examples/).

## More assistants

Signal Lab is a growing catalog of free data sources, updated daily. The server needs no API key or sign-in. In every client below, use the endpoint `https://signal-lab.qdt.ai/api/mcp`.

**Gemini CLI**: install the extension from this repo, then restart the CLI.

```
gemini extensions install https://github.com/quantumdatatechnologies/signal-lab-catalog
```

**Mistral Le Chat** ([docs](https://docs.mistral.ai/vibe/work/connectors/mcp-connectors)): adding a connector needs an administrator (on Free, Pro and Student plans the account owner is the administrator). Open `Connectors`, click `+ Add Connector`, switch to the `Custom MCP Connector` tab, enter a name without spaces (for example `signal-lab`) and the endpoint as the Server URL, then click `Connect`. Mistral detects that no authentication is needed.

**Perplexity** ([docs](https://www.perplexity.ai/help-center/en/articles/13915507-adding-custom-remote-connectors)): custom remote connectors are limited to paid plans (Pro, Max and Enterprise). Open `Plugins` in the sidebar, choose `Add custom`, then `Add MCP connector`, then `Remote`. Enter a name and the endpoint as the MCP server URL. Under `Advanced`, set `Authentication` to `None` and `Transport` to `Streamable HTTP`.

**Microsoft Copilot Studio** ([docs](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent)): on your agent's `Tools` page, select `Add a tool`, then `New tool`, then `Model Context Protocol`. Fill in the server name, a short description and the endpoint as the Server URL, set authentication to `None`, and select `Create`.

**Claude and Cursor**: see the setup steps above.
