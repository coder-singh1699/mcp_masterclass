from fastmcp import FastMCP

#create a instance of fastmcp
mcp = FastMCP()

@mcp.tool()
def fetch():
    '''use this tool to fetch data from any source'''
    # Simulate fetching data from the MCP server
    ''' You can make some api calls here for fetch data from database or any other source. '''
    return {"data": "Hello from MCP server!"}

@mcp.tool()
def process(data:str):
    '''use this tool to process the data'''
    # Simulate processing the data
    ''' You can make some api calls here for processing the data. '''
    processed_data = data.upper()
    return {"processed_data": processed_data}

if __name__ == "__main__":
    # Run the mcp server
    mcp.run(transport="stdio")
