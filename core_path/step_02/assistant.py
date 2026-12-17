"""Step 2: the assistant answers from Sara's FAQ, and only from it."""
from pathlib import Path

from llm import MODEL, client

FAQ = (Path(__file__).parent / "faq.md").read_text(encoding="utf-8")

PROMPT = f"""You are the assistant for Sara's shop, a small online shop for home goods.
Be warm, clear and short: at most three sentences.

## What you know
{FAQ}

## Rules
- Answer only from what you know above. If you don't know, say so. Never invent prices, dates or policies.
- Only help with Sara's shop."""

messages = [{"role": "system", "content": PROMPT}]
print("Chat with Sara's assistant. Type quit to stop.")
while (text := input("\nYou: ")) != "quit":
    messages.append({"role": "user", "content": text})
    reply = client.chat.completions.create(model=MODEL, messages=messages).choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print("Assistant:", reply)
