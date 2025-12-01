import asyncio
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.mcp import MCPTools
from dotenv import load_dotenv
load_dotenv()

async def main():
    # Initialize and connect to the Streamable HTTP MCP server
    mcp_tools = MCPTools(
        url="https://docs.agno.com/mcp",
        transport="streamable-http"
    )

    await mcp_tools.connect()

    try:
        agent = Agent(
            model=OpenAIChat(id="gpt-4"),
            tools=[mcp_tools]
        )

        await agent.aprint_response(
            "What can you tell me about MCP support in Agno?",
            stream=True
        )

    finally:
        # Always close the connection when done
        await mcp_tools.close()


if __name__ == "__main__":
    asyncio.run(main())
