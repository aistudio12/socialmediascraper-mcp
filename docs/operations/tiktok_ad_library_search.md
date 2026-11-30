# Ad Library Search — `tiktok_ad_library_search`

Platform: **tiktok**. Method and route: `GET /v1/tiktok/ad_library_search`.

Ad Library Search. See request parameters, response format and published request pricing.

This reference describes the published contract and the local MCP adapter. Example inputs are documentation fixtures, not captured customer data. No live paid data request was made to generate this page.

## Discover this operation through MCP

Call `list_operations`:

```json
{
  "search": "tiktok_ad_library_search",
  "platform": "tiktok",
  "limit": 5
}
```

Then call `describe_operation`:

```json
{
  "operation_id": "tiktok_ad_library_search"
}
```

## Parameters

| Field | Type | Required | Constraints |
| --- | --- | --- | --- |
| `query` | string | no | See the input schema below. |
| `advertiser_name` | string | no | See the input schema below. |
| `adv_biz_ids` | string | no | See the input schema below. |
| `start_time` | integer | no | See the input schema below. |
| `end_time` | integer | no | See the input schema below. |
| `region` | string | no | {"enum": ["all", "AT", "BE", "BG", "BR", "CH", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GB", "GR", "HR", "HU", "IE", "IS", "IT", "LI", "LT", "LU", "LV", "MT", "NL", "NO", "PL", "PT", "RO", "SE", "SI", "SK", "TR"], "default": "all"} |
| `cursor` | string | no | See the input schema below. |

### Exact adapter input schema

```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string"
    },
    "advertiser_name": {
      "type": "string"
    },
    "adv_biz_ids": {
      "type": "string"
    },
    "start_time": {
      "type": "integer"
    },
    "end_time": {
      "type": "integer"
    },
    "region": {
      "type": "string",
      "enum": [
        "all",
        "AT",
        "BE",
        "BG",
        "BR",
        "CH",
        "CY",
        "CZ",
        "DE",
        "DK",
        "EE",
        "ES",
        "FI",
        "FR",
        "GB",
        "GR",
        "HR",
        "HU",
        "IE",
        "IS",
        "IT",
        "LI",
        "LT",
        "LU",
        "LV",
        "MT",
        "NL",
        "NO",
        "PL",
        "PT",
        "RO",
        "SE",
        "SI",
        "SK",
        "TR"
      ],
      "default": "all"
    },
    "cursor": {
      "type": "string"
    }
  },
  "required": [],
  "additionalProperties": false
}
```

## Preview before a paid request

Call `preview_request` with this schema-checked fixture:

```json
{
  "operation_id": "tiktok_ad_library_search",
  "parameters": {
    "query": "The Creator Loop"
  },
  "idempotency_key": "docs-preview-tiktok_ad_library_search"
}
```

The actual offline planner returned this request plan:

```json
{
  "operation_id": "tiktok_ad_library_search",
  "method": "GET",
  "url": "https://socialmediascraper.org/v1/tiktok/ad_library_search?query=The+Creator+Loop",
  "body": null,
  "idempotency_key": "docs-preview-tiktok_ad_library_search",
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

Declared response kind: `search`. Catalog live-status label: `verified`; this is provider metadata, not a fresh independent live-call test.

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
