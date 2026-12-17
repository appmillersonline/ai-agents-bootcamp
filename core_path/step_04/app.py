"""Step 4: the assistant can use one tool: it looks up an order."""
import gradio as gr

from llm import MODEL, client
from prompt import PROMPT
from tools import TOOLS, run_tool


def chat(message, history):
    messages = [{"role": "system", "content": PROMPT}] + history + [{"role": "user", "content": message}]
    reply = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS).choices[0].message
    if reply.tool_calls:                      # the model asked to use the tool
        messages.append(reply)
        for call in reply.tool_calls:
            messages.append(run_tool(call))   # run it and give the model the result
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS).choices[0].message
    return reply.content


gr.ChatInterface(chat, title="Sara's shop", examples=["Where is order 1042? My email is maya@example.com"]).launch()
