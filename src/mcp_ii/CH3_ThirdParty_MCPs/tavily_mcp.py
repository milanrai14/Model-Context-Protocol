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

    tool_search = [tool for tool in tools if tool.name == "tavily_search"][0]
    result = await tool_search.ainvoke({"query": "What is the capital city of Nepal?"})
    print("Tool result: ", result)


if __name__ == "__main__": 
    asyncio.run(main())
