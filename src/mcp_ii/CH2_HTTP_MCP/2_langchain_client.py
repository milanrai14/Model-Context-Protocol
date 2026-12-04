
from langchain.mcp import MCPAdapter
import asyncio
import os
import sys

# MCPAdapter is a class from LangChain that allows LangChain
# or LangGraph to connect to multiple MCP servers through one client interface.

# Path to the current chapter directory
current_dir = os.path.dirname(os.path.abspath(__file__))

# Path to the repository root
project_root = os.path.dirname(
    os.path.dirname(
        os.path.dirname(current_dir)
    )
)

# Path to the CH1_CreateMCP directory
mcp_server_script = os.path.join(
    project_root,
    "src",
    "mcp_ii",
    "CH1_CreateMCP",
    "1_first_mcp_server_stdio.py"
)

venv_path = os.path.join(project_root, ".venv")

python_path = os.path.join(
    venv_path,
    "Scripts",
    "python.exe"
)

async def main():

    # Create an instance of the MCPAdapter
    client = MCPAdapter(

        # MCP Server Configuration
        {
            "mcpServers": {
                "data_fetch_mcp_stdio": {
                    "command": python_path,
                    "args": [str(mcp_server_script)]
                },

                "data_fetch_mcp_http": {
                    "url": "http://127.0.0.1:806 0/mcp"
                }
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


if __name__ == "__main__":
    asyncio.run(main())
