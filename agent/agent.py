import requests
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MCP_URL = "http://localhost:8000"

# Fetch tools from MCP
tools_response = requests.get(f"{MCP_URL}/tools").json()["tools"]

# Convert to OpenAI format
tools = []
for tool in tools_response:
    tools.append({
        "type": "function",
        "function": {
            "name": tool["name"],
            "description": tool["description"],
            "parameters": tool["parameters"]
        }
    })

messages = [
    {"role": "system", "content": "You are a learning assistant. Use tools when needed."},
    {"role": "user", "content": "Explain Kafka partitioning and check my progress"}
]

def call_mcp_tool(name, args):
    res = requests.post(f"{MCP_URL}/tools/{name}", json=args)
    return res.json()

for _ in range(5):

    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    # Tool call
    if message.tool_calls:
        # Add the assistant's message with tool calls
        messages.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                {
                    "id": tool_call.id,
                    "type": "function",
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments
                    }
                } for tool_call in message.tool_calls
            ]
        })

        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            args = eval(tool_call.function.arguments)  # Convert JSON string to dict

            result = call_mcp_tool(tool_name, args)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

    else:
        print("FINAL ANSWER:\n", message.content)
        break