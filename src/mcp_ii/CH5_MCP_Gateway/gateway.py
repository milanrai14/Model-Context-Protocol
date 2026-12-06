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
                "command": r"C:\Users\user\OneDrive\Desktop\MCP II\.venv\Scripts\agentic_terminal.exe",
                "args": []
            }
        }
    }
)

mcp.mount(terminal_proxy)

async def list_all_tools():
    tools = await mcp.list_tools()

    print(f"\nTotal tools: {len(tools)}")
    print("\nAvailable tools:")

    for index, tool in enumerate(tools, start=1):
        print(f"{index}. {tool.name}")
        print(f"   Description: {tool.description}")

if __name__ == "__main__": 
    asyncio.run(list_all_tools())
    #Run the MCP Server
    mcp.run(
        
        transport="streamable-http",
        host="127.0.0.1",
        port=8070
    )