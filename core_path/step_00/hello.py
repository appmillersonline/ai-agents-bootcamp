"""Step 0: check your setup. It tells you which model you're using and asks it one question."""
from llm import MODEL, PROVIDER, client

print(f"Using {PROVIDER}: {MODEL}")
response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Say hello to Sara's shop in one short sentence."}],
)
print(response.choices[0].message.content)
