"""Step 9: the agent loop, but the tools now come from an MCP server instead of being imported."""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from llm import MODEL, client
from prompt import PROMPT

SERVER = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).parent / "shop_server.py")])


def as_openai_tool(t):
    """MCP describes a tool slightly differently: repack it in the format the model understands."""
    return {"type": "function", "function": {"name": t.name, "description": t.description or "", "parameters": t.inputSchema}}


async def run_agent_async(message, history=()):
    async with stdio_client(SERVER) as (read, write), ClientSession(read, write) as session:
        await session.initialize()
        tools = [as_openai_tool(t) for t in (await session.list_tools()).tools]   # ask the server what it can do
        messages = [{"role": "system", "content": PROMPT}] + list(history) + [{"role": "user", "content": message}]
        for _ in range(10):
            reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tools).choices[0].message
            if not reply.tool_calls:
                return reply.content
            messages.append(reply)
            for call in reply.tool_calls:
                print("MCP tool:", call.function.name, call.function.arguments)
                result = await session.call_tool(call.function.name, json.loads(call.function.arguments))
                messages.append({"role": "tool", "tool_call_id": call.id, "content": result.content[0].text if result.content else ""})
        return "Sorry, I couldn't finish that. Sara will help you by email."


def run_agent(message, history=()):
    return asyncio.run(run_agent_async(message, history))
