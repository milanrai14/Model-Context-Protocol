from langchain_mcp_adapters.client import MultiServerMCPClient 
# MultiServerMCPClinet is a class from LangChain MCP Adapters that allows our langChain or LangGraph to connect to multiple MCP servers through a single clinet interface.
import asyncio
import os 

mcp_server_script = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "1_first_mcp_server_stdio.py"
)

#path to the virtual environment 
venv_path = os.path.join((os.path.dirname(os.path.dirname(os.path.abspath(__path__)))), ".venv")



async def main():
    #Create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(

    #MCP Server Config (JSON)

    {
        "data_fetch_mcp_stdio ": {
            "transport": "stdio", 
            "command": r"C:\Users\user\OneDrive\Desktop\MCP II\.venv\Scripts\python.exe", 
            "args": [r"C:\Users\user\OneDrive\Desktop\MCP II\src\mcp_ii\CH1_CreateMCP\1_first_mcp_server_stdio.py"]
        }
    }

    )

    #list the tools 
    tools = await client.get_tools()
    print("Availabel tools: ", tools)

    for tool in tools: 
        print(tool.name)


if __name__ == "__main__":
    asyncio.run(main()) 

