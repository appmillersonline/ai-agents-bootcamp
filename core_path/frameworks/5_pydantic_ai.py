# /// script
# dependencies = ["pydantic-ai-slim[openai]>=1.0", "python-dotenv", "requests"]
# ///
"""The Core Path agent in Pydantic AI (one of the "other frameworks"). Run: uv run 5_pydantic_ai.py"""
import os

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")
from pydantic_ai import Agent                                   # noqa: E402
from pydantic_ai.models.openai import OpenAIChatModel           # noqa: E402
from pydantic_ai.providers.openai import OpenAIProvider         # noqa: E402

from pick import API_KEY, BASE_URL, FREE, MODEL, PROVIDER       # noqa: E402
from shop import PROMPT, QUESTION, TOOLS                        # noqa: E402

model = OpenAIChatModel(MODEL, provider=OpenAIProvider(base_url=BASE_URL, api_key=API_KEY))
agent = Agent(model, instructions=PROMPT, tools=TOOLS,  # steps 1 + 4
              model_settings={"extra_body": {"think": False}} if FREE else None)

print("Using", PROVIDER + ":", MODEL)
result = agent.run_sync(QUESTION)  # step 5
print("Assistant:", result.output)
