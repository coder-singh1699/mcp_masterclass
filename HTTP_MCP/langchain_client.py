from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

print("Starting MultiServerMCPClient...")
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
print(f"Project root directory: {PROJECT_ROOT}")
mcp_server_script = os.path.join(PROJECT_ROOT, "CreateMCP", "first_mcp_server_stdio.py")
print(f"Starting MCP server from script: {mcp_server_script}")
vnev_path = os.path.join(PROJECT_ROOT, ".venv/bin/python")
print(f"Using virtual environment python path: {vnev_path}")

async def main():
    # create an instance of MultiServerMCPClient
    client = MultiServerMCPClient(
    #mcp server config (json)
    {
        "data_fetch_mcp_stdio":{
            "transport" : "stdio",
            "command" : vnev_path,
            "args" : [str(mcp_server_script)]
        },
        "data_fetch_mcp_http":{
            "transport" : "streamable-http",
            "url" : "http://localhost:8050/mcp"
        }
    } # type: ignore
    )

    #list the tools available in the server
    tools = await client.get_tools()
    print(f"Available tools: {tools}")

if __name__ == "__main__":
    asyncio.run(main())