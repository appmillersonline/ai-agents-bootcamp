"""The same rule as llm.py in every step: USE_FREE=yes (or no key) -> free Ollama, else OpenAI, else Claude."""
import os

from dotenv import load_dotenv

load_dotenv()
FREE = os.getenv("USE_FREE", "").lower() in ("yes", "true", "1") or not (os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY"))

if FREE:
    PROVIDER, MODEL = "Ollama (free)", os.getenv("OLLAMA_MODEL", "qwen3:4b")
    BASE_URL, API_KEY = "http://localhost:11434/v1", "ollama"
elif os.getenv("OPENAI_API_KEY"):
    PROVIDER, MODEL = "OpenAI", "gpt-5.4-mini"
    BASE_URL, API_KEY = None, os.getenv("OPENAI_API_KEY")
else:
    PROVIDER, MODEL = "Claude", "claude-haiku-5-5"
    BASE_URL, API_KEY = "https://api.anthropic.com/v1/", os.getenv("ANTHROPIC_API_KEY")

# Claude-only frameworks (the Claude SDK and the Agent SDK) use your Claude key, or free Ollama, which also speaks Claude's format.
CLAUDE_FREE = FREE or not os.getenv("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:4b") if CLAUDE_FREE else "claude-haiku-5-5"
