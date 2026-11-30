# Transcript — `tiktok_transcript`

Platform: **tiktok**. Method and route: `GET /v1/tiktok/transcript`.

Transcript. See request parameters, response format and published request pricing.

This reference describes the published contract and the local MCP adapter. Example inputs are documentation fixtures, not captured customer data. No live paid data request was made to generate this page.

## Discover this operation through MCP

Call `list_operations`:

```json
{
  "search": "tiktok_transcript",
  "platform": "tiktok",
  "limit": 5
}
```

Then call `describe_operation`:

```json
{
  "operation_id": "tiktok_transcript"
}
```

## Parameters

| Field | Type | Required | Constraints |
| --- | --- | --- | --- |
| `url` | string | yes | See the input schema below. |
| `language` | string | no | See the input schema below. |
| `allow_long_transcription` | boolean | no | {"default": false} |
| `use_ai_as_fallback` | string | no | See the input schema below. |

### Exact adapter input schema

```json
{
  "type": "object",
  "properties": {
    "url": {
      "type": "string"
    },
    "language": {
      "type": "string"
    },
    "allow_long_transcription": {
      "type": "boolean",
      "default": false
    },
    "use_ai_as_fallback": {
      "type": "string"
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
  "operation_id": "tiktok_transcript",
  "parameters": {
    "url": "https://www.tiktok.com/@stoolpresidente/video/7499229683859426602"
  },
  "idempotency_key": "docs-preview-tiktok_transcript"
}
```

The actual offline planner returned this request plan:

```json
{
  "operation_id": "tiktok_transcript",
  "method": "GET",
  "url": "https://socialmediascraper.org/v1/tiktok/transcript?url=https%3A%2F%2Fwww.tiktok.com%2F%40stoolpresidente%2Fvideo%2F7499229683859426602",
  "body": null,
  "idempotency_key": "docs-preview-tiktok_transcript",
  "estimated_usd": "0.073320000",
  "price_version": "2026-11-23.retail-1",
  "spec_version": "2026-11-23.2",
  "live_status": "awaiting_live_verification",
  "warning": "Snapshot estimate only. Check current prices before enabling paid execution."
}
```

The preview only constructs and validates a plan. It does not retrieve profiles, comments or transcripts. Replace the fixture with inputs appropriate to your authorized research task.

## Price, result and pagination

Published snapshot estimate: **USD 0.073320000 per request**, price version `2026-11-23.retail-1`. Check the [current operation catalog](https://socialmediascraper.org/apis/) and [current pricing](https://socialmediascraper.org/pricing/) before enabling a paid call.

Declared response kind: `transcript`. Catalog live-status label: `awaiting_live_verification`; this is provider metadata, not a fresh independent live-call test.

Declared pagination fields: `[]`. The adapter sends one request, with no automatic pagination. Each additional page requires deliberate planning and a distinct idempotency key.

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
