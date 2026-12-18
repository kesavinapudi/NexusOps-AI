import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "api.mcp_server"]
    )

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()

            print("Available MCP tools:")
            for tool in tools.tools:
                print(tool.name)

            result = await session.call_tool(
                "top_store", arguments={}
            )

            print("\nMCP tool response:")
            print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())