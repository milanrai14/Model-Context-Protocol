
from langchain.mcp import MCPAdapter
import asyncio
import os
import sys

# MCPAdapter is a class from LangChain that allows LangChain
# or LangGraph to connect to multiple MCP servers through one client interface.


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

    # Create an instance of the MCPAdapter
    client = MCPAdapter(

        # MCP Server Configuration
        {
            "mcpServers": {
                # "data_fetch_mcp_stdio": {
                #     "command": python_path,
                #     "args": [str(mcp_server_script)]
                # },

                "data_fetch_mcp_http": {
                    "url": "http://127.0.0.1:8060/mcp"
                }
            }
        }

    )

    # Connect to the MCP servers and list the tools
    async with client:

        tools = await client.list_tools()

        print("Available tools: ", tools)

        for tool in tools:
            print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())
