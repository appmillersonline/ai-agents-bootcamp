# AI Agents Bootcamp

The code for every lecture, section by section.

## Get started

1. Install uv and git (see Section 0).
2. In this folder, run `uv sync`.
3. Copy `.env.example` to `.env` and paste your API key.
4. Run your first AI call: `uv run s00_start_here/first_call.py`

## Running files

- Run every file from this folder with `uv run`, for example `uv run s04_digital_twin/echo_chat.py`. `uv sync` already installed every package (Gradio included) into this project's `.venv`, so you don't need `pip install`.
- Prefer the Run button in VS Code? Pick this project's Python once: Ctrl+Shift+P (Cmd+Shift+P on Mac), "Python: Select Interpreter", then the one inside `ai-agents-bootcamp/.venv`. Otherwise VS Code may use a different Python that doesn't have the packages.
- Some files only build something for another file to use (for example `s04_digital_twin/twin/context.py` builds the prompt for `app.py`). Run the file the lecture runs.

## One key, or none

Sections 4 and 5 do this for you: if `OPENAI_API_KEY` in `.env` is empty, they use your Claude key automatically, with no changes needed.

Many other projects use the OpenAI library too. You don't need an OpenAI key for them: the same library can talk to Claude, or to a free model on your own computer. Change the client line and the model name:

```python
import os
from openai import OpenAI

# Claude, with your Anthropic key from .env
client = OpenAI(base_url="https://api.anthropic.com/v1/", api_key=os.getenv("ANTHROPIC_API_KEY"))
model = "claude-haiku-5-5"

# Or free, with Ollama running on your computer (first: ollama pull qwen3:4b)
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
model = "qwen3:4b"
```

Use `model` wherever the file says `"gpt-5.4-mini"`. The rest of the code (tools, the agent loop) stays the same. For the Agents SDK sections, `s06_agents_sdk/any_model.py` already does this. The sections built on the Claude SDK and Claude Code need a Claude key. Free local models are slower and make more mistakes, but they're fine for learning. The lecture "Which Key Does Each Section Need? One Key, or Completely Free" walks through this.

## Folders

One folder per section, in course order. When a lecture shows a code file, the path at the top of the code window (for example `ai-agents-bootcamp / s09_back_office / invoice_reader.py`) tells you where to find it here.

- `s00_start_here/`: Start Here: setup and your first AI call
- `s01_how_models_work/`: How AI Models Work
- `s02_what_agents_are/`: What AI Agents Really Are
- `s03_model_showdown/`: Project: Model Showdown
- `s04_digital_twin/`: Project: Your Digital Twin
- `s05_business_lab/`: Business Lab: Customer-Facing Agents
- `s06_agents_sdk/`: OpenAI Agents SDK
- `s07_anthropic_sdk/`: Anthropic SDK: build agents with Claude
- `s08_claude_analyst/`: Project: Claude Analyst
- `s09_back_office/`: Business Lab: Back-Office Agents (invoice processor, meeting-notes agent)
- `s10_sales_team/`: Project: AI Sales Team
- `s11_deep_research/`: Project: Deep Research Agent
- `s12_growth_hiring/`: Business Lab: Growth and Hiring Agents
- `s13_crewai/`: CrewAI
- `s14_marketing/`: Business Lab: Marketing Agents
- `s15_langchain/`: LangChain and LangGraph
- `s16_sidekick/`: Project: The Sidekick
- `s17_approvals/`: Business Lab: Operations Agents (approvals)
- `s17_inbox/`: Business Lab: Operations Agents (inbox)
- `s18_frameworks/`: Other Frameworks and How to Choose
- `s18_mastra/`: Other Frameworks: Mastra (TypeScript)
- `s19_mcp/`: MCP: plug any tool into any agent
- `s20_claude_code/`: Claude Code and the Claude Agent SDK
- `s21_shop_ops/`: Project: Shop Ops Agent
- `s22_data_agents/`: Business Lab: Data and Knowledge Agents
- `s23_trading_floor/`: Capstone: AI Trading Floor
- `s24_wrap_up/`: Wrap-Up
- `s25_helpdesk/`: New Agent Every Week
- `data/`: sample data for Sara's shop (not real customers)
- `outbox/`: draft replies the agents write (nothing is sent)

Never share or upload your `.env` file.
