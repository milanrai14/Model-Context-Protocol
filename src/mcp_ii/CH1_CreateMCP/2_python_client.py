import os 
import asyncio
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, Client

#ClientSession : ClientSession manages the communication sesssion between an MCP Client and an MCP Server
#StdioServerParameters: StdioServerParameters defines hoe to launch and congigure an MCP server using standard input and standard output (STDIO) and it tells the client which server program to execute and how to execute it.
"""
parameter   Meaning
command     Program used to start the server
args        Argument passed to the program
env         Environment variables for the server process
"""
#stdio_client: stdio_client creates the STDIO communication connection between our mcp server and mcp client

# path to the MCP server Script 
import os

mcp_server_script = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "1_first_mcp_server_stdio.py"
)
print("Starting MCP server from script: ", mcp_server_script)

#Create server parameters
server_params = StdioServerParameters(
    command="python", 
    args=[str(mcp_server_script)], 
    env={}
)

#Create a client session
async def main(): 
    async with stdio_client(server_params) as (read, write): 
        async with ClientSession(read, write) as session: 
            await session.initialize()
            # Fetch the tools 
            tools = await session.list_tools()
            print("Availabe tools: ", tools)

            # use fetch tool 
            result = await session.call_tool("process", arguments={"path": '/path/to/data'})
            print("Result: ",result)


if __name__ == "__main__":
    asyncio.run(main())