from langchain_mcp_adapters.client import MultiServerMCPClient 
# MultiServerMCPClinet is a class from LangChain MCP Adapters that allows our langChain or LangGraph to connect to multiple MCP servers through a single clinet interface.
import asyncio
import os 

mcp_server_script = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "1_first_mcp_server_stdio.py"
)

# Path to the current Python file's directory
current_dir = os.path.dirname(os.path.abspath(__file__))

# Path to the repository root
project_root = os.path.dirname(
    os.path.dirname(
        os.path.dirname(current_dir)
    )
)

# Path to the shared virtual environment
venv_path = os.path.join(project_root, ".venv")

# Path to the Python executable inside the virtual environment
python_path = os.path.join(
    venv_path,
    "Scripts",
    "python.exe"
)

async def main():
    #Create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(

    #MCP Server Config (JSON)

    {
        "data_fetch_mcp_stdio  ": {
            "transport": "stdio", 
            "command": python_path, 
            "args": [str(mcp_server_script)]
        }, 
        "data_fetch_mcp_http": {
            "transport": "streamable-http", 
            "url": "https://localhost:8050/mcp"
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

