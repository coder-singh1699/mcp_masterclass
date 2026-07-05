import os
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client
import asyncio

# Path to the MCP server scriptw
mcp_server_script = os.path.join((os.path.dirname(os.path.abspath(__file__))), "first_mcp_server_stdio.py")
print(f"Starting MCP server from script: {mcp_server_script}")

#create server parameters
server_params = StdioServerParameters(
    command="python",
    args=[str(mcp_server_script)],
    env={}
)

#create client session
async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as client_session:
            await client_session.initialize()
            # Fetch the tools 
            tools = await client_session.list_tools()
            print(f"Available tools: {tools}")

            #use the process tool
            result = await client_session.call_tool("process", arguments = {"data": {"name": "John Doe","age": 30,"city": "New York"}})
            print(f"Result: {result}")

if __name__ == "__main__":
    asyncio.run(main())