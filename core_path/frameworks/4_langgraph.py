# /// script
# dependencies = ["langchain>=1.0", "langchain-openai>=1.0", "grandalf", "python-dotenv", "requests"]
# ///
"""The Core Path agent in LangChain and LangGraph. Run: uv run 4_langgraph.py"""
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from pick import API_KEY, BASE_URL, FREE, MODEL, PROVIDER
from shop import PROMPT, QUESTION, TOOLS

llm = ChatOpenAI(model=MODEL, base_url=BASE_URL, api_key=API_KEY,
                 extra_body={"think": False} if FREE else None)
agent = create_agent(model=llm, tools=TOOLS, system_prompt=PROMPT)  # steps 1 + 4

agent.get_graph().print_ascii()  # step 5: the graph
print("Using", PROVIDER + ":", MODEL)
result = agent.invoke({"messages": [("user", QUESTION)]}, {"recursion_limit": 21})
print("Assistant:", result["messages"][-1].content)
