# Hosted MCP, local MCP and REST

SocialMediaScraper offers several integration surfaces. Choose one explicitly: authentication settings, tool names and spending controls are not interchangeable.

## Hosted MCP with OAuth

The official remote endpoint is `https://socialmediascraper.org/mcp`, using Streamable HTTP. The provider's [current setup instructions](https://socialmediascraper.org/SKILL.md) describe browser sign-in and explicit account-owner consent.

For Codex:

```sh
codex mcp add socialmediascraper --url https://socialmediascraper.org/mcp
codex mcp login socialmediascraper
```

For Claude Code:

```sh
claude mcp add --transport http socialmediascraper https://socialmediascraper.org/mcp
```

Then authenticate from the client's `/mcp` flow as documented by the service. These are provider-documented commands, not a claim that this documentation revision performed those clients' interactive OAuth steps.

An existing customer key can instead authenticate the remote endpoint with `Authorization: Bearer <customer_api_key>`. Configure the value in the client's environment/secret manager. For the exact Codex bearer-token option and Claude HTTP configuration, follow the [official setup guide](https://socialmediascraper.org/SKILL.md). OAuth grants and direct API keys have different revocation paths; website logout alone is not documented as connection revocation.

The provider describes the hosted flow as `search_operations`, then `get_operation`, then a bounded `query` with `request_key` and `max_price_usd`. It also describes `get_request` for uncertain outcomes and `get_usage`/`get_limits` for the connected account. This is not the local Python adapter's four-tool contract. No paid hosted query was performed to produce this guide.

## Local Python stdio MCP

This repository exposes `list_operations`, `describe_operation`, `preview_request` and opt-in `execute_request`. The first three use a bundled catalog without an API key. Local execution uses a customer key on REST requests and an estimated per-process reservation counter.

Use [the local installation guide](getting-started.md) if you want offline schema discovery and a plan before connecting paid data. Its local estimated ceiling is not the hosted service's `max_price_usd` argument and is not an account-wide cap.

## Native Node development client

The [Node implementation](https://github.com/aistudio12/socialmediascraper-mcp-node) has a public GitHub development release and its own setup instructions. It is not published on npm, so do not invent an `npx` package installation. Tests and runtime requirements belong to that project; Python stdio verification does not certify Node or desktop clients.

## Direct REST for SaaS and workflow builders

Use HTTPS with a customer key in `x-api-key` and a documented `Idempotency-Key`. Select the exact operation from [OpenAPI](https://socialmediascraper.org/openapi.json), inspect its input schema and price, then authorize the intended request. Store credentials in your backend or workflow secret store, not frontend code or public templates.

The [official API docs](https://socialmediascraper.org/docs/) and [operation catalog](https://socialmediascraper.org/apis/) describe current fields and request-status handling. [20 research workflows](skills/index.md) show how the resulting data can support creator research, content planning and evidence-backed analysis.
