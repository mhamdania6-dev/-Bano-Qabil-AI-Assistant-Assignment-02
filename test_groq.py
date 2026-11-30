import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv(dotenv_path=Path.cwd() / ".env", override=True)

groq_key = os.getenv("GROQ_API_KEY")

if not groq_key:
    raise SystemExit("ERROR: GROQ_API_KEY is missing.")

# Configure Groq
llm = ChatOpenAI(
    api_key=groq_key,
    model="openai/gpt-oss-20b",
    base_url="https://api.groq.com/openai/v1",
    temperature=0
)

# Test model response
print("GROQ LLM CONNECTION TEST")
print("------------------------")
print("Provider: Groq")
print("Model: openai/gpt-oss-20b")

response = llm.invoke(
    "In one sentence, explain what Bano Qabil is."
)

print("\nMODEL RESPONSE:")
print(response.content)

if not response.content:
    raise RuntimeError("Groq returned an empty response.")

print("\nGROQ LLM TEST PASSED")
