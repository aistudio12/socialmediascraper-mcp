# Post Comments — `reddit_post_comments_post`

Platform: **reddit**. Method and route: `POST /v1/reddit/post_comments_post`.

Post Comments. See request parameters, response format and published request pricing.

This reference describes the published contract and the local MCP adapter. Example inputs are documentation fixtures, not captured customer data. No live paid data request was made to generate this page.

## Discover this operation through MCP

Call `list_operations`:

```json
{
  "search": "reddit_post_comments_post",
  "platform": "reddit",
  "limit": 5
}
```

Then call `describe_operation`:

```json
{
  "operation_id": "reddit_post_comments_post"
}
```

## Parameters

| Field | Type | Required | Constraints |
| --- | --- | --- | --- |
| `url` | string | yes | Reddit post URL |
| `sort` | string | no | Comment sort for the first page: confidence (Best), top, new, old, controversial, or qa (Q&A). Use confidence, not best, for Best. Best is the recommended starting point for collecting more comments; browser checks found substantially more top-level comments with Best and Top than with the default, New, or Old on the tested post. This is not a guarantee for every post. Reddit can return different subsets for each sort. For broader coverage, start separate confidence, new, and old runs and deduplicate by comment ID. Follow each run's returned cursors unchanged; a cursor retains its sort, so changing sort does not change an existing cursor chain. Paginate nested replies separately. No sort guarantees every comment or the displayed total. If omitted, the post URL's supported sort is used when present; otherwise Reddit chooses its default. Supported by both GET query parameters and POST JSON-body parameters.; {"enum": ["confidence", "top", "new", "old", "controversial", "qa"]} |
| `trim` | boolean | no | Set to true for a trimmed down version of the response |
| `cursor` | string | no | One opaque cursor returned by the previous response to get more comments or replies. Do not combine multiple cursors. |

### Exact adapter input schema

```json
{
  "type": "object",
  "properties": {
    "url": {
      "type": "string",
      "description": "Reddit post URL"
    },
    "sort": {
      "type": "string",
      "description": "Comment sort for the first page: confidence (Best), top, new, old, controversial, or qa (Q&A). Use confidence, not best, for Best. Best is the recommended starting point for collecting more comments; browser checks found substantially more top-level comments with Best and Top than with the default, New, or Old on the tested post. This is not a guarantee for every post. Reddit can return different subsets for each sort. For broader coverage, start separate confidence, new, and old runs and deduplicate by comment ID. Follow each run's returned cursors unchanged; a cursor retains its sort, so changing sort does not change an existing cursor chain. Paginate nested replies separately. No sort guarantees every comment or the displayed total. If omitted, the post URL's supported sort is used when present; otherwise Reddit chooses its default. Supported by both GET query parameters and POST JSON-body parameters.",
      "enum": [
        "confidence",
        "top",
        "new",
        "old",
        "controversial",
        "qa"
      ]
    },
    "trim": {
      "type": "boolean",
      "description": "Set to true for a trimmed down version of the response"
    },
    "cursor": {
      "type": "string",
      "description": "One opaque cursor returned by the previous response to get more comments or replies. Do not combine multiple cursors."
    }
  },
  "required": [
    "url"
  ],
  "additionalProperties": false
}
```

## Preview before a paid request

Call `preview_request` with this schema-checked fixture:

```json
{
  "operation_id": "reddit_post_comments_post",
  "parameters": {
    "url": "example"
  },
  "idempotency_key": "docs-preview-reddit_post_comments_post"
}
```

The actual offline planner returned this request plan:

```json
{
  "operation_id": "reddit_post_comments_post",
  "method": "POST",
  "url": "https://socialmediascraper.org/v1/reddit/post_comments_post",
  "body": {
    "url": "example"
  },
  "idempotency_key": "docs-preview-reddit_post_comments_post",
  "estimated_usd": "0.002444000",
  "price_version": "2026-11-23.retail-1",
  "spec_version": "2026-11-23.2",
  "live_status": "verified",
  "warning": "Snapshot estimate only. Check current prices before enabling paid execution."
}
```

The preview only constructs and validates a plan. It does not retrieve profiles, comments or transcripts. Replace the fixture with inputs appropriate to your authorized research task.

## Price, result and pagination

Published snapshot estimate: **USD 0.002444000 per request**, price version `2026-11-23.retail-1`. Check the [current operation catalog](https://socialmediascraper.org/apis/) and [current pricing](https://socialmediascraper.org/pricing/) before enabling a paid call.

Declared response kind: `comments`. Catalog live-status label: `verified`; this is provider metadata, not a fresh independent live-call test.

Declared pagination fields: `["cursor"]`. The adapter sends one request, with no automatic pagination. Each additional page requires deliberate planning and a distinct idempotency key.

The contract supplies response descriptions rather than a complete concrete data example for every operation. Inspect actual returned fields and retain source references; do not invent metrics or assume transcript coverage.

## Authentication and errors

Offline discovery, inspection and preview need no API key. Optional execution needs a customer key in the local environment, prepaid credits and explicit opt-in/confirmation; see [authentication and billing](../authentication-and-billing.md). The local process budget is an estimate, not an account-level spending cap.

| HTTP status | Contract description |
| --- | --- |
| 200 | Bounded normalized public-data response |
| 400 | Invalid input |
| 401 | Invalid API key |
| 402 | Insufficient credits |
| 503 | Service temporarily unavailable |

For a timeout or uncertain result, inspect request status/account usage before retrying. Do not turn invalid-input, authentication or insufficient-credit failures into an automatic retry loop. Preserve the original request key for the same logical request.

## Continue building

- [Read the four MCP tools](../tools.md).
- [Choose a research Skill](../skills/index.md).
- [Browse the official API documentation](https://socialmediascraper.org/docs/).
- [Return to all operation references](index.md).
