"""Picks your AI model from the .env file, so no other file ever needs editing.

USE_FREE=yes                -> Ollama, free, on your own computer (even if you also have keys)
else OPENAI_API_KEY         -> OpenAI
else ANTHROPIC_API_KEY      -> Claude
else (no key at all)        -> Ollama, free
"""
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

if os.getenv("USE_FREE", "").lower() in ("yes", "true", "1"):
    PROVIDER, MODEL = "Ollama (free)", os.getenv("OLLAMA_MODEL", "qwen3:4b")
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
elif os.getenv("OPENAI_API_KEY"):
    PROVIDER, MODEL = "OpenAI", "gpt-5.4-mini"
    client = OpenAI()
elif os.getenv("ANTHROPIC_API_KEY"):
    PROVIDER, MODEL = "Claude", "claude-haiku-5-5"
    client = OpenAI(base_url="https://api.anthropic.com/v1/", api_key=os.getenv("ANTHROPIC_API_KEY"))
else:
    PROVIDER, MODEL = "Ollama (free)", os.getenv("OLLAMA_MODEL", "qwen3:4b")
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

if PROVIDER == "Ollama (free)":   # free models are slower: switch off their "thinking" so answers come faster
    _create = client.chat.completions.create
    client.chat.completions.create = lambda **kwargs: _create(extra_body={"think": False}, **kwargs)
