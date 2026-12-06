from fastmcp import FastMCP
from fastmcp.server import create_proxy

import asyncio
mcp = FastMCP()


@mcp.tool()
async def fetch(): 
    '''Use this tool to fetch data from a source.'''
    #Simulate fetching data from a source 
    '''You can make some API calls here or fetch data from database'''
    return {"data": "Hello, MCP"}

@mcp.tool()
async def process(path: str): 
    '''Use this tool to process the fetched data.'''

    #Simulate processing the fetched data
    '''You can perfrom some data transformation here'''
    return {"processed_data": f"Data has been processed at path: {path}"}


# Mount the tools to the MCP Instance
# Mount DuckDuckGo MCP Server
ddg_proxy = create_proxy(
    {
        "mcpServers": {
            "ddg_mcp": {
                "command": "uvx",
                "args": ["duckduckgo-mcp-server"]
            }
        }
    }
)

mcp.mount(ddg_proxy)

# Mount Agentic Terminal MCP Server
terminal_proxy = create_proxy(
    {
        "mcpServers": {
            "agentic_terminal": {
                "command": "uvx",
                "args": ["agentic-terminal"]
            }
        }
    }
)

mcp.mount(terminal_proxy)

async def list_all_tools():
    tools = await mcp.get_tools()

    print(f"\nTotal tools: {len(tools)}")
    print("\nAvailable tools:")

    for index, (name, tool) in enumerate(tools.items(), start=1):
        print(f"{index}. {name}")


if __name__ == "__main__": 
    asyncio.run(list_all_tools())
    #Run the MCP Server
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8070)
