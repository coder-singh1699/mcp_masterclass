from fastmcp import FastMCP

# Create an instance of FastMCP
mcp = FastMCP()


@mcp.tool()
def fetch_http():
    # Simulate fetching data from a source and return it
    '''You can make some API calls here or fetch data from a database. For this example, we will return a static dictionary.'''
    data = {
        "name": "John Doe",
        "age": 30,
        "city": "New York"
    }
    return {"data": data}


@mcp.tool()
def process_http(data: dict) -> dict:
    # Simulate processing the data and return the result
    '''You can perform some data processing here. For this example, we will just return a message.'''
    processed_data = f"Processed data for {data['name']} from {data['city']}."
    return {"result": processed_data}

if __name__ == "__main__":
    # Run the FastMCP server
    mcp.run(
        transport="streamable-http", 
        host="0.0.0.0",
        port=8050
        )  # Use http transport for communication