import os
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client
import asyncio

#path to our mcp server script
mcp_server_script = os.path.join(os.path.dirname(__file__), "first_mcpserver_stdio.py")
print(f"Starting MCP server from script: {mcp_server_script}")

## create server parameters 
server_params = StdioServerParameters(
    command="python",  # Command to start the MCP server
    args=[str(mcp_server_script)],  # Additional arguments for the server command
    env={}
)

##create a client session
async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            # Fetch the tools
            tools = await session.list_tools()
            print(f"Available Tools: {tools}")

if __name__ == "__main__":
    asyncio.run(main())