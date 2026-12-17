"""Chat with the digital twin in your browser: Gradio sends every message, plus the history, to chat()."""
import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
import os
from context import SYSTEM_PROMPT

load_dotenv()
client = OpenAI() if os.getenv("OPENAI_API_KEY") else OpenAI(base_url="https://api.anthropic.com/v1/", api_key=os.getenv("ANTHROPIC_API_KEY"))  # no OpenAI key? it uses Claude
MODEL = "gpt-5.4-mini" if os.getenv("OPENAI_API_KEY") else "claude-haiku-5-5"

def chat(message, history):
    history = [{"role": h["role"], "content": h["content"]} for h in history]
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history + [{"role": "user", "content": message}]
    response = client.chat.completions.create(model=MODEL, messages=messages)
    return response.choices[0].message.content


gr.ChatInterface(chat, title="Chat with Maya's digital twin").launch()
