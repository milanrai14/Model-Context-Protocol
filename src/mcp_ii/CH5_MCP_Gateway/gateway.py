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
mcp.mount(
    FastMCP.as_proxy({
        "mcpServer": {
            "ddg_mcp": {"command": "uvx", "args": ["duckduckgo-mcp-server"]}, 
            "agentic_terminal": {"command":"uvx", "args": ["agentic-terminal-mcp-server"]}
        }
    })
)

mcp.mount(
    FastMCP.as_proxy({
        "mcpServer": {
            "agentic_terminal": {"command":"uvx", "args": ["agentic-terminal"]}
        }
    })
)



if __name__ == "__main__": 
    #Run the MCP Server
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8070)
