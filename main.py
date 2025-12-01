# from agno.agent import Agent
# from agno.models.openai import OpenAIChat
# from dotenv import load_dotenv
# import os
# load_dotenv()
# # Create your Agent
# agent = Agent(
#     model=OpenAIChat(id="gpt-4o"),
#     instructions="You are a helpful AI assistant.",
#     markdown=True,
# )

# # Run
# agent.print_response("What is artificial intelligence?", stream=True)


# from agno.agent import Agent
# from agno.models.openai import OpenAIChat
# from agno.tools.mcp import MCPTools
# from dotenv import load_dotenv
# import os
# load_dotenv()
# agent = Agent(
#     model=OpenAIChat(id="gpt-4o-mini"),
#      # Add the Agno MCP server to the Agent
#     tools=[MCPTools(transport="streamable-http", url="https://docs.agno.com/mcp")],
#     instructions="You are a helpful AI assistant.Answer the question using Agno MCP server.",
#     markdown=True,
# )
# agent.print_response("What is agno workflow and tell are you using any tools or mcp to answer", stream=True)


from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb
from dotenv import load_dotenv
import os
load_dotenv()

agent = Agent(
    model=OpenAIChat(id="gpt-4o"),
    db=SqliteDb(db_file="agent.db"),  # Store conversations
    add_history_to_context=True,  # Remember previous messages
    instructions="You are a helpful AI assistant.",
    markdown=True,
)
# agent.print_response("My name is John", session_id="123")
agent.print_response("Hello", session_id="test-session")