import os, json
from dotenv import load_dotenv
from groq import Client

load_dotenv()
client = Client(api_key=os.getenv('GROQ_API_KEY'))

message = [
    {"role": "system", "content": "You are a helpful travel booking assistant."},
    {"role": "user", "content": "Search flights from Delhi to Mumbai on 2026-06-25"},
]

tools = [
    {
        "type": "function",
        "function": {
            "name": "search_flights",
            "description": "Search flights between two cities on a given date.",
            "parameters": {
                "type": "object",
                "properties": {
                    "origin": {"type": "string"},
                    "destination": {"type": "string"},
                    "date": {"type": "string"},
                },
                "required": ["origin", "destination", "date"],
                "additionalProperties": False,
            },
        },
    },
]

response = client.chat.completions.create(
    model='llama-3.3-70b-versatile',
    messages=message,
    tools=tools,
    tool_choice='auto',
)

print('type:', type(response))
print('repr:', repr(response))
print('dir:', [a for a in dir(response) if not a.startswith('_')])

try:
    print('to_dict:', response.to_dict())
except Exception as exc:
    print('to_dict failed:', exc)

try:
    print('output_text:', getattr(response, 'output_text', None))
except Exception as exc:
    print('output_text failed:', exc)
