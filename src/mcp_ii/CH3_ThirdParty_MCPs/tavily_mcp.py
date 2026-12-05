import os 
from dotenv import load_dotenv
from langchain.mcp import MCPAdapter
import asyncio
load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY: 
    raise ValueError("Tavily API key not found.")

async def main(): 
    #Create an instance of the MCPAdapter 
    client = MCPAdapter(
        #MCP Server Config
        {
            "tavily_mcp_http": {
                "transport": "streamable-http", 
                "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={TAVILY_API_KEY}"
            }
        }
    )

    #list the tools 
    tools = await client.list_tools()
    print(f"Total Available tool: {len(tools)}")
    for tool in tools: 
        print("Available tool: ", tool.name)
