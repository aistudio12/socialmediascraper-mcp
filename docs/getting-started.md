# Install and connect SocialMediaScraper MCP

Start with local discovery and a request preview. This path needs Python 3.11+, an internet connection to install dependencies, and an MCP-capable client. It does not need a SocialMediaScraper API key or a funded account until you choose to execute data requests.

## Install a pinned runtime

Check that `python3 --version` is at least 3.11, then create an isolated environment:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install "git+https://github.com/aistudio12/socialmediascraper-mcp@0153137aaf8aec4643e99eba77934819e8bd2f6c"
.venv/bin/python -m pip show socialmediascraper-mcp
```

On Windows PowerShell, replace `.venv/bin/python` with `.venv\Scripts\python.exe`. The installed executable is `.venv/bin/socialmediascraper-mcp` on macOS/Linux and `.venv\Scripts\socialmediascraper-mcp.exe` on Windows.

This is a source installation from a public commit. Do not replace it with `pip install socialmediascraper-mcp` and assume a PyPI release exists. Dependencies are downloaded during installation; offline tool behavior means subsequent discovery and previews do not call the data API, not that dependency installation needs no network.

## Configure the local stdio connection

Use your client's documented MCP configuration location and an absolute executable path:

```json
{
  "mcpServers": {
    "socialmediascraper": {
      "command": "/absolute/path/to/.venv/bin/socialmediascraper-mcp",
      "env": {
        "SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS": "false",
        "SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD": "0"
      }
    }
  }
}
```

Reload the client's MCP connection when required. The process communicates over standard input/output, so opening the command in a terminal may simply wait for protocol messages. A running process is not itself proof that a client discovered the tools.

The expected tool names are `list_operations`, `describe_operation`, `preview_request` and `execute_request`. The last remains present for discovery but is disabled unless you deliberately opt in.

## Verify the stdio connection

The repository includes [an executable Python MCP-client walkthrough](../examples/offline_walkthrough.py). From a clone of this documentation revision, run it with the environment where the package is installed:

```sh
.venv/bin/python examples/offline_walkthrough.py
```

It lists the four tools, searches for `youtube_profile`, describes it, and previews synthetic input `UC_example_channel`. It does not call `execute_request`. The output should include a plan URL containing `/v1/youtube/profile?channel_id=UC_example_channel`, the bundled price version and a warning that the price is a snapshot estimate.

This example was run using the real stdio transport. It verifies protocol interaction, not every desktop client's settings UI. If the process cannot start, confirm the absolute executable path and Python version before introducing credentials.

## Give the agent a bounded first task

> Search the local catalog for YouTube profile lookup. Describe its accepted identifiers and preview channel_id UC_example_channel with key onboarding-preview-001. Explain the plan and estimated price. Do not execute or paginate.

The value is a placeholder, not a retrieved channel. A preview should validate `channel_id`; `channelId` is not an accepted input alias. See [tool contracts](tools.md) and [the operation reference](operations/youtube_profile.md).

## Continue to data and research

Choose a workflow from [all 20 Skills](skills/index.md). For real data, create/manage a key on the [website](https://socialmediascraper.org/), review [current API documentation](https://socialmediascraper.org/docs/) and [pricing](https://socialmediascraper.org/pricing/), then follow [authentication and explicit execution](authentication-and-billing.md).
