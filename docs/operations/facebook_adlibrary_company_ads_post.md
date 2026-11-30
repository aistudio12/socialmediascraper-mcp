# Company Ads — `facebook_adlibrary_company_ads_post`

Platform: **facebook**. Method and route: `POST /v1/facebook/adlibrary_company_ads_post`.

Company Ads. See request parameters, response format and published request pricing.

This reference describes the published contract and the local MCP adapter. Example inputs are documentation fixtures, not captured customer data. No live paid data request was made to generate this page.

## Discover this operation through MCP

Call `list_operations`:

```json
{
  "search": "facebook_adlibrary_company_ads_post",
  "platform": "facebook",
  "limit": 5
}
```

Then call `describe_operation`:

```json
{
  "operation_id": "facebook_adlibrary_company_ads_post"
}
```

## Parameters

| Field | Type | Required | Constraints |
| --- | --- | --- | --- |
| `pageId` | string | no | The intended company's Facebook Page ID. Use pageId for accurate Page selection instead of relying on the companyName lookup. You can get it from Search for Companies; verify that the result is the company you want. Provide pageId or companyName. |
| `companyName` | string | no | Company name for a convenience lookup. We look up the Page for you, but the match may not be the company you intended and can lead to inaccurate results. Use pageId to target the correct company. Provide companyName or pageId. |
| `country` | string | no | This can only be one country. It has to be the 2 letter code for the country. It defaults to ALL. |
| `status` | string | no | Status of the ad. Defaults to ACTIVE.; {"enum": ["ALL", "ACTIVE", "INACTIVE"]} |
| `media_type` | string | no | Media type of the ad. Defaults to ALL. Meme refers to ads with image and text. Not sure why they call it meme.; {"enum": ["ALL", "IMAGE", "VIDEO", "MEME", "IMAGE_AND_MEME", "NONE"]} |
| `language` | string | no | Language to filter ads on. Needs to be 2 letter language code, ie EN, ES, FR, etc |
| `sort_by` | string | no | Sort by impressions (high to low), or Most Recent (relevancy_monthly_grouped). Defaults to impressions.; {"enum": ["total_impressions", "relevancy_monthly_grouped"]} |
| `start_date` | string | no | Start date to search for. Format: YYYY-MM-DD |
| `end_date` | string | no | End date to search for. Format: YYYY-MM-DD |
| `trim` | boolean | no | Set to true for a trimmed down version of the response |
| `cursor` | string | no | Cursor to paginate through results |

At least one usable value is required in each group: `[["pageId", "companyName"]]`. These are resolved metadata references; accepted request property names remain exactly as declared in the schema.

### Exact adapter input schema

```json
{
  "type": "object",
  "properties": {
    "pageId": {
      "type": "string",
      "description": "The intended company's Facebook Page ID. Use pageId for accurate Page selection instead of relying on the companyName lookup. You can get it from Search for Companies; verify that the result is the company you want. Provide pageId or companyName."
    },
    "companyName": {
      "type": "string",
      "description": "Company name for a convenience lookup. We look up the Page for you, but the match may not be the company you intended and can lead to inaccurate results. Use pageId to target the correct company. Provide companyName or pageId."
    },
    "country": {
      "type": "string",
      "description": "This can only be one country. It has to be the 2 letter code for the country. It defaults to ALL."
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
      "description": "Media type of the ad. Defaults to ALL. Meme refers to ads with image and text. Not sure why they call it meme.",
      "enum": [
        "ALL",
        "IMAGE",
        "VIDEO",
        "MEME",
        "IMAGE_AND_MEME",
        "NONE"
      ]
    },
    "language": {
      "type": "string",
      "description": "Language to filter ads on. Needs to be 2 letter language code, ie EN, ES, FR, etc"
    },
    "sort_by": {
      "type": "string",
      "description": "Sort by impressions (high to low), or Most Recent (relevancy_monthly_grouped). Defaults to impressions.",
      "enum": [
        "total_impressions",
        "relevancy_monthly_grouped"
      ]
    },
    "start_date": {
      "type": "string",
      "description": "Start date to search for. Format: YYYY-MM-DD"
    },
    "end_date": {
      "type": "string",
      "description": "End date to search for. Format: YYYY-MM-DD"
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
  "additionalProperties": false
}
```

## Preview before a paid request

Call `preview_request` with this schema-checked fixture:

```json
{
  "operation_id": "facebook_adlibrary_company_ads_post",
  "parameters": {
    "pageId": "example"
  },
  "idempotency_key": "docs-preview-facebook_adlibrary_company_ads_post"
}
```

The actual offline planner returned this request plan:

```json
{
  "operation_id": "facebook_adlibrary_company_ads_post",
  "method": "POST",
  "url": "https://socialmediascraper.org/v1/facebook/adlibrary_company_ads_post",
  "body": {
    "pageId": "example"
  },
  "idempotency_key": "docs-preview-facebook_adlibrary_company_ads_post",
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

Declared response kind: `collection`. Catalog live-status label: `awaiting_live_verification`; this is provider metadata, not a fresh independent live-call test.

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
