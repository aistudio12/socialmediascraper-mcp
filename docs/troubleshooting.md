# Troubleshoot a SocialMediaScraper MCP workflow

Identify the stage that failed: local startup, discovery, parameter validation, explicit execution, provider response or research interpretation. Adding a real API key does not repair a local schema error.

## The server is not discovered

Confirm Python 3.11+, the environment's installed package, the absolute executable path and your client's MCP configuration location. Reload the connection after editing settings. The stdio process waits for protocol messages; a quiet terminal is not necessarily an error. Run [the Python client walkthrough](getting-started.md#verify-the-stdio-connection) to separate protocol startup from a desktop UI issue.

## Search returns no matching operation

`list_operations` searches identifiers and summaries. Try a platform and a specific capability such as `profile`, `comments` or `transcript`, then inspect [the catalog](operations/index.md). Use offset and limit to page through the local catalog. It is not a natural-language web search or a promise of an endpoint for every task.

## Unknown field or missing identifier

Call `describe_operation` and use the exact request-schema spelling. For YouTube profile lookup, `channel_id` is valid; `channelId` remains invalid. The adapter resolves an inconsistent source metadata reference without rewriting incoming JSON. Do not relax validation or add unsupported filter names to make a preview pass.

Some operations need one identifier from an alternatives group, rather than all identifiers. Empty strings do not satisfy the alternative-field check. Query and POST-body fields differ by operation. The [individual reference pages](operations/index.md) show the exact schema and tested offline plan.

## Paid execution is disabled

This is the default behavior. Offline discovery and preview work without a key. Execution needs an explicit environment opt-in, a local key, a sufficient estimated process budget, `confirm_paid_request: true`, and price-confirmation strings matching the preview. Enabling execution is a deliberate account-owner decision, not a troubleshooting shortcut.

## Price or duplicate confirmation is rejected

Preview the same operation and parameters and use its exact estimate/version. Do not reuse another operation's price. The local process blocks an execution key already attempted by that process; restarting to bypass that protection does not establish that an earlier request was unbilled. Investigate the original outcome first.

## The provider returns an error or a request times out

The operation contract lists declared response statuses. Examples include invalid input, invalid API key, insufficient credits or temporary service unavailability. Check the exact operation's response descriptions. Do not loop on authentication, insufficient balance or invalid-input errors.

The local executor has a 45-second request timeout and a 2 MiB response limit. A timeout, oversized response or non-JSON body can leave a billed outcome uncertain. The response may omit `data` or `http_status` in some error branches. Use the official [dashboard](https://socialmediascraper.org/dashboard/) and documented [API request-status flow](https://socialmediascraper.org/docs/) before deciding on a manual retry; preserve the logical request's idempotency key and input.

## The data is missing or not comparable

An absent transcript is not evidence that a video has no speech. Missing follower counts, inaccessible posts, unavailable comments and partial pagination are coverage gaps. Preserve source URLs, retrieval time, sample criteria and returned metric definitions. Do not compare platform metrics as though they were identical or present a bounded comment sample as the whole audience.

The [20 research Skills](skills/index.md) define useful outputs and evidence limits. For an unsupported or unclear capability, consult [current documentation](https://socialmediascraper.org/docs/) rather than inventing an endpoint.
