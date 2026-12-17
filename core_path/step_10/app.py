"""Step 10: put it online with a public link."""
import gradio as gr

from agent import run_agent
from guardrails import is_allowed


def chat(message, history):
    if not is_allowed(message):              # guardrail: check the message before the agent sees it
        return "Sorry, I can only help with Sara's shop."
    return run_agent(message, history)


gr.ChatInterface(chat, title="Sara's shop", examples=['I want a refund for order 1041, ana@example.com. I changed my mind.', 'Write my history essay.']).launch(share=True)   # share=True gives you a public link anyone can open
