import os 
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, Client


# path to the MCP server Script 
import os

mcp_server_script = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "1_first_mcp_server_stdio.py"
)
print("Starting MCP server from script: ", mcp_server_script)