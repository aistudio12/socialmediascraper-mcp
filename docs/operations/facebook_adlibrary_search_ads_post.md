# Search — `facebook_adlibrary_search_ads_post`

Platform: **facebook**. Method and route: `POST /v1/facebook/adlibrary_search_ads_post`.

Search. See request parameters, response format and published request pricing.

This reference describes the published contract and the local MCP adapter. Example inputs are documentation fixtures, not captured customer data. No live paid data request was made to generate this page.

## Discover this operation through MCP

Call `list_operations`:

```json
{
  "search": "facebook_adlibrary_search_ads_post",
  "platform": "facebook",
  "limit": 5
}
```

Then call `describe_operation`:

```json
{
  "operation_id": "facebook_adlibrary_search_ads_post"
}
```

## Parameters

| Field | Type | Required | Constraints |
| --- | --- | --- | --- |
| `query` | string | yes | Keyword to search for |
| `sort_by` | string | no | Sort by impressions (high to low), or Most Recent (relevancy_monthly_grouped). Defaults to impressions.; {"enum": ["total_impressions", "relevancy_monthly_grouped"]} |
| `search_type` | string | no | If you want to search by exact phrase or not; {"enum": ["keyword_unordered", "keyword_exact_phrase"]} |
| `ad_type` | string | no | Search for all ads or only political and issue ads; {"enum": ["all", "political_and_issue_ads"]} |
| `country` | string | no | This can only be one country. It has to be the 2 letter code for the country. It defaults to ALL. |
| `language` | string | no | Language to filter ads on. Needs to be a 2 letter language code, such as EN, ES, or FR. |
| `status` | string | no | Status of the ad. Defaults to ACTIVE.; {"enum": ["ALL", "ACTIVE", "INACTIVE"]} |
| `media_type` | string | no | Media type of the ad. Defaults to ALL. Meme just means the ad has text and an image. No clue why they call it meme.; {"enum": ["ALL", "IMAGE", "VIDEO", "MEME", "IMAGE_AND_MEME", "NONE"]} |
| `start_date` | string | no | Impressions start date. Needs to be in YYYY-MM-DD format. |
| `end_date` | string | no | Impressions end date. Needs to be in YYYY-MM-DD format. |
| `trim` | boolean | no | Set to true for a trimmed down version of the response |
| `cursor` | string | no | Cursor to paginate through results |

### Exact adapter input schema

```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "Keyword to search for"
    },
    "sort_by": {
      "type": "string",
      "description": "Sort by impressions (high to low), or Most Recent (relevancy_monthly_grouped). Defaults to impressions.",
      "enum": [
        "total_impressions",
        "relevancy_monthly_grouped"
      ]
    },
    "search_type": {
      "type": "string",
      "description": "If you want to search by exact phrase or not",
      "enum": [
        "keyword_unordered",
        "keyword_exact_phrase"
      ]
    },
    "ad_type": {
      "type": "string",
      "description": "Search for all ads or only political and issue ads",
      "enum": [
        "all",
        "political_and_issue_ads"
      ]
    },
    "country": {
      "type": "string",
      "description": "This can only be one country. It has to be the 2 letter code for the country. It defaults to ALL."
    },
    "language": {
      "type": "string",
      "description": "Language to filter ads on. Needs to be a 2 letter language code, such as EN, ES, or FR."
    },
    "status": {
      "type": "string",
      "description": "Status of the ad. Defaults to ACTIVE.",
      "enum": [
        "ALL",
        "ACTIVE",
        "INACTIVE"
      ]
    },
    "media_type": {
      "type": "string",
      "description": "Media type of the ad. Defaults to ALL. Meme just means the ad has text and an image. No clue why they call it meme.",
      "enum": [
        "ALL",
        "IMAGE",
        "VIDEO",
        "MEME",
        "IMAGE_AND_MEME",
        "NONE"
      ]
    },
    "start_date": {
      "type": "string",
      "description": "Impressions start date. Needs to be in YYYY-MM-DD format."
    },
    "end_date": {
      "type": "string",
      "description": "Impressions end date. Needs to be in YYYY-MM-DD format."
    },
    "trim": {
      "type": "boolean",
      "description": "Set to true for a trimmed down version of the response"
    },
    "cursor": {
      "type": "string",
      "description": "Cursor to paginate through results"
    }
  },
  "required": [
    "query"
  ],
  "additionalProperties": false
}
```

## Preview before a paid request

Call `preview_request` with this schema-checked fixture:

```json
{
  "operation_id": "facebook_adlibrary_search_ads_post",
  "parameters": {
    "query": "example"
  },
  "idempotency_key": "docs-preview-facebook_adlibrary_search_ads_post"
}
```

The actual offline planner returned this request plan:

```json
{
  "operation_id": "facebook_adlibrary_search_ads_post",
  "method": "POST",
  "url": "https://socialmediascraper.org/v1/facebook/adlibrary_search_ads_post",
  "body": {
    "query": "example"
  },
  "idempotency_key": "docs-preview-facebook_adlibrary_search_ads_post",
  "estimated_usd": "0.002444000",
  "price_version": "2026-11-23.retail-1",
  "spec_version": "2026-11-23.2",
  "live_status": "awaiting_live_verification",
  "warning": "Snapshot estimate only. Check current prices before enabling paid execution."
}
```

The preview only constructs and validates a plan. It does not retrieve profiles, comments or transcripts. Replace the fixture with inputs appropriate to your authorized research task.

## Price, result and pagination

Published snapshot estimate: **USD 0.002444000 per request**, price version `2026-11-23.retail-1`. Check the [current operation catalog](https://socialmediascraper.org/apis/) and [current pricing](https://socialmediascraper.org/pricing/) before enabling a paid call.

Declared response kind: `search`. Catalog live-status label: `awaiting_live_verification`; this is provider metadata, not a fresh independent live-call test.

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
