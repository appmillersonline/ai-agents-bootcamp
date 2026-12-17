"""Step 1: Sara's assistant talks in her shop's voice, in the terminal. It remembers the conversation."""
from llm import MODEL, client

PROMPT = """You are the assistant for Sara's shop, a small online shop for home goods.
Be warm, clear and short: at most three sentences."""

messages = [{"role": "system", "content": PROMPT}]
print("Chat with Sara's assistant. Type quit to stop.")
while (text := input("\nYou: ")) != "quit":
    messages.append({"role": "user", "content": text})
    reply = client.chat.completions.create(model=MODEL, messages=messages).choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print("Assistant:", reply)
