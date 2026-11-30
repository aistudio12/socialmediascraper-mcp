# Search Jobs — `linkedin_search_jobs`

Platform: **linkedin**. Method and route: `GET /v1/linkedin/search_jobs`.

Search Jobs. See request parameters, response format and published request pricing.

This reference describes the published contract and the local MCP adapter. Example inputs are documentation fixtures, not captured customer data. No live paid data request was made to generate this page.

## Discover this operation through MCP

Call `list_operations`:

```json
{
  "search": "linkedin_search_jobs",
  "platform": "linkedin",
  "limit": 5
}
```

Then call `describe_operation`:

```json
{
  "operation_id": "linkedin_search_jobs"
}
```

## Parameters

| Field | Type | Required | Constraints |
| --- | --- | --- | --- |
| `query` | string | yes | See the input schema below. |
| `location` | string | no | See the input schema below. |
| `date_posted` | string | no | {"enum": ["last-24-hours", "last-week"]} |
| `company_id` | string | no | See the input schema below. |
| `cursor` | string | no | See the input schema below. |

### Exact adapter input schema

```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string"
    },
    "location": {
      "type": "string"
    },
    "date_posted": {
      "type": "string",
      "enum": [
        "last-24-hours",
        "last-week"
      ]
    },
    "company_id": {
      "type": "string"
    },
    "cursor": {
      "type": "string"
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
  "operation_id": "linkedin_search_jobs",
  "parameters": {
    "query": "software engineer"
  },
  "idempotency_key": "docs-preview-linkedin_search_jobs"
}
```

The actual offline planner returned this request plan:

```json
{
  "operation_id": "linkedin_search_jobs",
  "method": "GET",
  "url": "https://socialmediascraper.org/v1/linkedin/search_jobs?query=software+engineer",
  "body": null,
  "idempotency_key": "docs-preview-linkedin_search_jobs",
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
