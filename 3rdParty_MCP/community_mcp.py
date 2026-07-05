from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

async def main():
    # create an instance of MultiServerMCPClient
    client = MultiServerMCPClient(
    #mcp server config (json)
    {
        "data_fetch_mcp_stdio":{
            "transport" : "stdio",
            "command" : "uvx",
            "args" : ["duckduckgo-mcp-server"]
        }
    }
    )

    #list the tools available in the server
    tools = await client.get_tools()
    for tool in tools:
        print(f"Tool name: {tool.name}, Tool description: {tool.description}")

    fetch_tool = tools[0]  # Assuming the first tool is the fetch tool
    result = await fetch_tool.ainvoke({"query": "What is the capital of France?"})
    print(f"Result from fetch tool: {result}")

if __name__ == "__main__":
    asyncio.run(main())