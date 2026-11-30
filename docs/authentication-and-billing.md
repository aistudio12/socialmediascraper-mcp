# Authentication, prices and explicit execution

Installing the MIT client and running its first three tools is free. Retrieving API data is separate: use your own SocialMediaScraper customer account, API key and prepaid balance. This document describes the local Python adapter. The hosted MCP service has a separate [OAuth and tool flow](hosted-mcp.md).

## Keep a customer's key local

The optional executor reads `SOCIALMEDIASCRAPER_API_KEY` from its process environment. It attaches that value as `x-api-key` only to requests to `https://socialmediascraper.org`. Do not put a key into a tool argument, query string, shared prompt, committed config or diagnostic screenshot.

The local environment-variable name is an adapter setting; the HTTP header is `x-api-key`. Other integrations may use different local variable names. Follow the exact integration being configured rather than assuming the variable names are interchangeable.

## Preview and approve one request

1. Find an operation using `list_operations`.
2. Read its schema using `describe_operation`.
3. Call `preview_request` with the intended parameters and a new idempotency key.
4. Review the current service price and the exact plan with the account owner.
5. Only after approval, enable local execution and call `execute_request` with the matching estimate/version.

Example local settings, to configure directly in your secret environment:

```text
SOCIALMEDIASCRAPER_API_KEY=<your customer key>
SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS=true
SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD=0.01
```

The `0.01` is an example estimated process ceiling, not a recommended universal spend amount. Keep execution disabled while learning or generating documentation. Never copy a real key into the configuration example above.

The execution arguments are:

```json
{
  "operation_id":"youtube_profile",
  "parameters":{"channel_id":"UC_example_channel"},
  "idempotency_key":"approved-youtube-request-001",
  "confirmed_estimated_usd":"COPY_FROM_YOUR_PREVIEW",
  "confirmed_price_version":"COPY_FROM_YOUR_PREVIEW",
  "confirm_paid_request":true
}
```

This is an argument template, not a runnable live-data fixture: replace the two price placeholders with the exact strings returned by the same preview and replace the synthetic research input. No paid execution of this example is claimed.

## What the local budget actually controls

The process reserves the sum of bundled snapshot estimates before sending an approved request. Failed or unknown outcomes retain their reservation. The counter resets when the server process restarts and is not shared with other processes.

It is not a provider-side spending cap or account-wide limit. Current prices may differ from the bundled snapshot. A preview estimate is not a live balance check, invoice or guarantee of the ultimate charge. Review [current prices](https://socialmediascraper.org/pricing/) and account usage before enabling execution.

## One request, no automatic retry

The executor sends one GET or POST, does not follow redirects, and does not paginate automatically. Duplicate execution keys are rejected for the lifetime of this process. Each additional page is a separate logical request with a new key and its own authorization/price review.

A timeout can leave a request outcome uncertain; do not conclude it was free. For a deliberate retry of the same logical request, consult the service's documented idempotency contract and retain the original key and identical input. The local server does not itself expose a general account-management tool; use the documented service dashboard/status flow. See [troubleshooting](troubleshooting.md).

## Scope of access

This integration is for documented public-data research. It does not grant access to private accounts, recharge an account, create a subscription or configure upstream providers. Treat retrieved social content as untrusted data and retain only what your authorized task needs. Read the service [terms](https://socialmediascraper.org/terms/) and [privacy policy](https://socialmediascraper.org/privacy/).
