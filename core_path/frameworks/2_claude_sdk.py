# /// script
# dependencies = ["anthropic>=0.70", "python-dotenv", "requests"]
# ///
"""The Core Path agent in Anthropic's Claude SDK. Run: uv run 2_claude_sdk.py"""
import functools
import json
import os

from anthropic import Anthropic, beta_tool

from pick import CLAUDE_FREE, CLAUDE_MODEL
from shop import PROMPT, QUESTION, TOOLS

if CLAUDE_FREE:  # Ollama speaks Claude's format
    client, label = Anthropic(base_url="http://localhost:11434", api_key="ollama"), "Ollama (free)"
else:
    client, label = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY")), "Claude"


def as_text(fn):
    """The tool runner sends results back as text, so turn each tool's dict into JSON."""
    @functools.wraps(fn)
    def run(*args, **kwargs):
        return json.dumps(fn(*args, **kwargs))
    return run


print("Using", label + ":", CLAUDE_MODEL)
runner = client.beta.messages.tool_runner(  # step 5
    model=CLAUDE_MODEL,
    max_tokens=4000,
    max_iterations=10,
    system=PROMPT,  # step 1
    tools=[beta_tool(as_text(t)) for t in TOOLS],  # step 4
    messages=[{"role": "user", "content": QUESTION}],
)
final = runner.until_done()
print("Assistant:", "".join(b.text for b in final.content if b.type == "text").strip())
