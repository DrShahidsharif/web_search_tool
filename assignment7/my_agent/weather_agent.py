import requests
from agents import Agent, function_tool, set_tracing_disabled
from my_confg.gemini_confg import MODEL, weather_api_key 

set_tracing_disabled(True)
# --------------
# Weather Tool
# --------------
@function_tool
async def get_weather(city: str) -> str:
    """Fetch the current temperature for a given city."""
    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={weather_api_key}&q={city}&aqi=no"
        response = requests.get(url)
        data = response.json()
        temp_c = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        return f"The weather in {city} is {temp_c}°C with {condition}."
    except Exception as e:
        return f"Sorry, could not fetch weather for {city}. (Error: {e})"

weather_agent = Agent(
    name="Weather Assistant",
    instructions="You are a weather assistant. If a user asks about the weather in a city, use the weather tool to answer.",
    model=MODEL,
    tools=[get_weather],
)
