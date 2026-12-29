import json
import os
from openai import OpenAI
from dotenv import load_dotenv

weather_data = {
    "Chennai": {
        "temperature": 31,
        "condition": "light rain"
    },
    "Bangalore": {
        "temperature": 27,
        "condition": "cloudy"
    },
    "Mumbai": {
        "temperature": 29,
        "condition": "sunny"
    }
}

def get_weather(city):
    if city in weather_data:
        return weather_data[city]
    else:
        return {
            "error": "Weather information not available"
        }

weather_tool = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the weather information for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The name of the city."
                }
            },
            "required": ["city"],
            "additionalProperties": False
        },
        "strict": True
    }
}

tool_name = "get_weather"
tool_arguments = {
    "city": "Chennai"
}

print("FIRST MODEL RESPONSE : ")

print(
    "Tool requested:",
    f"{tool_name}({json.dumps(tool_arguments)})"
)

if tool_name == "get_weather":
    result = get_weather(tool_arguments["city"])

    print("\nTOOL RESULT : ")
    print(result)
print("\nFINAL ANSWER : ")
print(
    f"It is {result['temperature']} C "
    f"with {result['condition']} in Chennai."
)
