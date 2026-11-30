"""Connect to the real local MCP server and preview without a paid data request."""
import asyncio
import json
import sys
from mcp import Client
from mcp.client.stdio import StdioServerParameters


async def main():
    connection = StdioServerParameters(
        command=sys.executable,
        args=['-m', 'socialmediascraper_mcp.server'],
        env={'SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS': 'false',
             'SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD': '0'},
    )
    async with Client(connection) as client:
        tools = await client.list_tools()
        print(json.dumps({'tools': [tool.name for tool in tools.tools]}))
        for tool, arguments in [
            ('list_operations', {'search': 'youtube_profile', 'platform': 'youtube', 'limit': 5}),
            ('describe_operation', {'operation_id': 'youtube_profile'}),
            ('preview_request', {'operation_id': 'youtube_profile',
                                 'parameters': {'channel_id': 'UC_example_channel'},
                                 'idempotency_key': 'offline-walkthrough-001'}),
        ]:
            result = await client.call_tool(tool, arguments)
            if result.is_error:
                raise RuntimeError(f'{tool} failed')
            print(json.dumps({'tool': tool, 'result': result.structured_content}, ensure_ascii=False))


if __name__ == '__main__':
    asyncio.run(main())
