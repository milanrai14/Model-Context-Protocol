from langchain.mcp import MCPAdapter
import asyncio
import os
import sys


async def main():

    # Create an instance of the MCPAdapter
    client = MCPAdapter(
        {
            "mcpServers": {
                "data_fetch_mcp_stdio": {
                    "command": "uvx",
                    "args": [
                        "--refresh",
                        "--with",
                        "duckduckgo-mcp-server[browser]",
                        "duckduckgo-mcp-server",
                        "--search-backend",
                        "curl"
                    ]
                },
            }
        }
    )

    # Connect to the MCP servers and list the tools
    async with client:

        tools = await client.list_tools()

        print("Available tools: ", tools)
        print("Total tools: ", len(tools))

        for tool in tools:
            print(tool.name)

        #Search the tool
        # search_tool = next(tool for tool in tools if tool.name == "search")
        search_tool = tools[0]
        print("search tool: ", search_tool)

    result = await search_tool.ainvoke({
        "query": "What is the capital of France?",
        "max_results": 5
    })

    print("Tool result:", result)


if __name__ == "__main__":
    asyncio.run(main())
