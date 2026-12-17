# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["crewai>=1.15,<2", "python-dotenv", "requests"]
# ///
"""The Core Path agent in CrewAI. Run: uv run 3_crewai.py"""
import logging
import os

os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")
logging.disable(logging.WARNING)  # hide token-count warnings
from crewai import LLM, Agent, Crew, Task          # noqa: E402
from crewai.tools import tool                       # noqa: E402

from pick import FREE, MODEL, PROVIDER              # noqa: E402
from shop import PROMPT, QUESTION, TOOLS            # noqa: E402

if FREE:
    llm = LLM(model=f"ollama/{MODEL}", base_url="http://localhost:11434", context_window_size=32768)
else:
    llm = LLM(model=("openai/" if PROVIDER == "OpenAI" else "anthropic/") + MODEL)

assistant = Agent(
    role="Shop assistant",
    goal="Answer the customer correctly, using the tools.",
    backstory=PROMPT,  # step 1
    tools=[tool(t) for t in TOOLS],  # step 4
    llm=llm,
    max_iter=10,  # step 5
)
reply = Task(description=QUESTION, agent=assistant,
             expected_output="A short, warm reply to the customer.")

print("Using", PROVIDER + ":", MODEL)
print("Assistant:", Crew(agents=[assistant], tasks=[reply]).kickoff())
