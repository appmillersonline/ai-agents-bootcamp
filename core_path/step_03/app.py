"""Step 3: the same assistant in a chat window in your browser."""
import gradio as gr

from llm import MODEL, client
from prompt import PROMPT


def chat(message, history):
    messages = [{"role": "system", "content": PROMPT}] + history + [{"role": "user", "content": message}]
    return client.chat.completions.create(model=MODEL, messages=messages).choices[0].message.content


gr.ChatInterface(chat, title="Sara's shop", examples=["Do you ship abroad?", "Are the mugs dishwasher safe?"]).launch()
