# Documentation source and verification

This documentation expansion starts from Python MCP repository commit `0153137aaf8aec4643e99eba77934819e8bd2f6c`. The runtime source was fetched from the public remote main before inspection. The expansion changes documentation and adds an offline example. It also raises the setuptools build-backend minimum to 77.0.3, which supports the existing SPDX license-string metadata. It does not change executor behavior or claim a backend deployment.

On November 30, 2026, the official public OpenAPI, setup guide and `llms.txt` were retrieved successfully. The 197 operation definitions match the bundled schema's `paths`; top-level API title and description differ. This is contract comparison, not a fresh paid endpoint test. Source Skill instructions come from the separately identified public Skills repository revision.

## Checks actually performed

- Python 3.12 and MCP SDK 2.3.0: 18 runtime tests passed, including actual stdio and in-memory MCP clients, offline validation, opt-in rejection, duplicate/budget boundaries and mocked HTTP behavior.
- All 197 generated request fixtures passed the real adapter's offline planner while network opening was prohibited.
- The new example connects to the actual local stdio process, lists tools and performs discovery, description and preview. Its result is recorded separately when run.
- All 20 canonical Skills were installed with the official Skills CLI 1.5.18 using Node 22.22.3 in an isolated project. All 20 installed instruction files match the pinned source byte for byte. This verifies installation, not hosted OAuth, paid API calls, or Context7 retrieval.
- Documentation links, complete Skill coverage and Context7 schema/index/search checks are validated as separate stages. A file in GitHub is not by itself proof that Context7 has refreshed or can retrieve it.

## Limits

No customer API key or paid data request was used for documentation generation. These checks do not certify live social-data accuracy, account billing, every endpoint's current availability, every desktop MCP client, hosted OAuth interaction or a connected production workflow.

Synthetic fixtures illustrate request shape. Research recommendations are distinct from observed data. Catalog prices and status labels retain their provider-declared meaning; they are not independent live-call results.

The [official documentation](https://socialmediascraper.org/docs/), [catalog](https://socialmediascraper.org/apis/) and [pricing](https://socialmediascraper.org/pricing/) remain the pages to review before paid execution.
