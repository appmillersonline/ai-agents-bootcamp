"""Step 6: more tools: it opens tickets and hands customers to Sara."""
import gradio as gr

from agent import run_agent


def chat(message, history):
    return run_agent(message, history)


gr.ChatInterface(chat, title="Sara's shop", examples=['My vase arrived broken! Order 1042, maya@example.com', 'I want to talk to a person.']).launch()
