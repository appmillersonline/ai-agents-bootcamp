# /// script
# dependencies = ["openai-agents>=0.24", "python-dotenv", "requests"]
# ///
"""The Core Path agent in the OpenAI Agents SDK. Run: uv run 1_openai_agents_sdk.py"""
from agents import Agent, ModelSettings, OpenAIChatCompletionsModel, Runner, function_tool, set_tracing_disabled
from openai import AsyncOpenAI

from pick import API_KEY, BASE_URL, FREE, MODEL, PROVIDER
from shop import PROMPT, QUESTION, TOOLS

set_tracing_disabled(PROVIDER != "OpenAI")  # tracing needs an OpenAI key
client = AsyncOpenAI(base_url=BASE_URL, api_key=API_KEY)
model = OpenAIChatCompletionsModel(model=MODEL, openai_client=client)

agent = Agent(
    name="Shop assistant",
    instructions=PROMPT,  # step 1
    tools=[function_tool(t) for t in TOOLS],  # step 4
    model=model,
    model_settings=ModelSettings(extra_body={"think": False} if FREE else None),
)

print("Using", PROVIDER + ":", MODEL)
result = Runner.run_sync(agent, QUESTION, max_turns=10)  # step 5
print("Assistant:", result.final_output)
