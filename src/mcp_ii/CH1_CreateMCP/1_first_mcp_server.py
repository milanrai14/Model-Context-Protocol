from fastmcp import FastMCP

#Create an instace of FastMCP

mcp = FastMCP()


@mcp.tool()
def fetch(): 
    '''Use this tool to fetch data from a source.'''
    #Simulate fetching data from a source 
    '''You can make some API calls here or fetch data from database'''
    return {"data": "Hello, MCP"}