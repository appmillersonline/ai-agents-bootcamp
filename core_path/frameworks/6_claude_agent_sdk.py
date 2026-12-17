# /// script
# dependencies = ["claude-agent-sdk>=0.1", "python-dotenv", "requests"]
# ///
"""The Core Path agent on the Claude Agent SDK (Claude Code's engine). Run: uv run 6_claude_agent_sdk.py
Needs Claude Code installed (see SETUP.md). Uses your Claude key, or free Ollama."""
import inspect
import json
import os

import anyio
from claude_agent_sdk import ClaudeAgentOptions, ResultMessage, create_sdk_mcp_server, query, tool

from pick import CLAUDE_FREE, CLAUDE_MODEL
from shop import PROMPT, QUESTION, TOOLS


def as_sdk_tool(fn):
    """Wrap a plain function as an Agent SDK tool: same name, same description, text in, JSON out."""
    params = {p: str for p in inspect.signature(fn).parameters}

    @tool(fn.__name__, fn.__doc__, params)
    async def run(args):
        return {"content": [{"type": "text", "text": json.dumps(fn(**args))}]}
    return run


shop = create_sdk_mcp_server(name="shop", version="1.0.0",
                             tools=[as_sdk_tool(t) for t in TOOLS])
free_env = {"ANTHROPIC_BASE_URL": "http://localhost:11434", "ANTHROPIC_AUTH_TOKEN": "ollama", "ANTHROPIC_API_KEY": ""}
options = ClaudeAgentOptions(
    system_prompt=PROMPT,  # step 1
    mcp_servers={"shop": shop},  # steps 4 + 9
    tools=[],  # no files, no shell
    allowed_tools=[f"mcp__shop__{t.__name__}" for t in TOOLS],
    model=CLAUDE_MODEL,
    max_turns=10,  # step 5
    setting_sources=[],  # no local settings
    env=free_env if CLAUDE_FREE else {"ANTHROPIC_API_KEY": os.getenv("ANTHROPIC_API_KEY")},
)


async def main():
    print("Using", ("Ollama (free)" if CLAUDE_FREE else "Claude") + ":", CLAUDE_MODEL)
    async for message in query(prompt=QUESTION, options=options):
        if isinstance(message, ResultMessage):
            print("Assistant:", message.result)

anyio.run(main)
