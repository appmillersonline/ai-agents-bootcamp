"""Step 5: the agent loop: it uses several tools by itself, as many times as it needs."""
import gradio as gr

from agent import run_agent


def chat(message, history):
    return run_agent(message, history)


gr.ChatInterface(chat, title="Sara's shop", examples=['Is the candle trio in stock? And where is order 1042? Email maya@example.com']).launch()
