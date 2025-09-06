from agents import Agent, Runner, function_tool, set_tracing_disabled
from tavily import TavilyClient
import os
from dotenv import load_dotenv
import asyncio
from my_confg.gemini_confg import MODEL
from my_agent.weather_agent import weather_agent
set_tracing_disabled(True)

load_dotenv()
tavily_api_key = os.getenv("TAVILY_API_KEY")

tavily_client = TavilyClient(api_key=tavily_api_key)
set_tracing_disabled(True)  

# Wrap Tavily search as a function_tool
@function_tool
def web_search(query: str) -> str:
    """Search the web using Tavily API and return summarized results."""
    results = tavily_client.search(query)
    return str(results)

web_agent = Agent(
    name="websearch_tool_agent",
    instructions="You are a helpful AI agent that can search and extract information using Tavily.",
    tools=[web_search],
    model=MODEL
)

async def main():
        user_input = "What's the weather in karachi?"
        result = await Runner.run (weather_agent ,user_input)
        print("Final Result:", result.final_output)
if __name__ == "__main__":
   
    asyncio.run(main())