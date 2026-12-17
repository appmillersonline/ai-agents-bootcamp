"""The agent loop: ask the model, run the tools it asks for, and repeat until it answers."""
from llm import MODEL, client
from prompt import PROMPT
from tools import TOOLS, run_tool


def run_agent(message, history=()):
    messages = [{"role": "system", "content": PROMPT}] + list(history) + [{"role": "user", "content": message}]
    for _ in range(10):                       # at most 10 rounds, so it can never loop forever
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS).choices[0].message
        if not reply.tool_calls:
            return reply.content
        messages.append(reply)
        for call in reply.tool_calls:
            messages.append(run_tool(call))
    return "Sorry, I couldn't finish that. Sara will help you by email."
