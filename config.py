
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)


# Read OpenRouter configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "mistralai/mistral-small-3.2-24b-instruct"
)

if not OPENROUTER_API_KEY:
    raise ValueError(
        "OPENROUTER_API_KEY is missing. Check your .env file."
    )


# Connect to OpenRouter
llm = ChatOpenAI(
    model=OPENAI_MODEL,
    temperature=0.2,
    max_tokens=4000,
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


# Read Tavily API configuration
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY:
    raise ValueError(
        "TAVILY_API_KEY is missing. Check your .env file."
    )


# Configure Tavily Search
tavily_search = TavilySearch(
    max_results=5,
    topic="general"
)


# Read LangSmith configuration
LANGSMITH_TRACING = os.getenv(
    "LANGSMITH_TRACING", "false"
).lower() == "true"

LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
LANGSMITH_PROJECT = os.getenv(
    "LANGSMITH_PROJECT",
    "Learning_Path_Optimizer"
)

LANGSMITH_ENDPOINT = os.getenv(
    "LANGSMITH_ENDPOINT",
    "https://api.smith.langchain.com"
)

if LANGSMITH_TRACING and not LANGSMITH_API_KEY:
    raise ValueError(
        "LANGSMITH_API_KEY is missing. Check your .env file."
    )


print("OpenRouter configuration loaded successfully!")
print("Tavily Search configuration loaded successfully!")

if LANGSMITH_TRACING:
    print("LangSmith tracing is enabled!")
    print(f"LangSmith project: {LANGSMITH_PROJECT}")
else:
    print("LangSmith tracing is disabled.")
