from tavily import TavilyClient
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API key from .env
api_key = os.getenv("TAVILY_API_KEY")

# Check API key
if not api_key:
    raise ValueError("TAVILY_API_KEY not found in .env file")

print("API Key Loaded Successfully")

# Create Tavily client
client = TavilyClient(api_key=api_key)

# Search query
response = client.search(
    query="Latest AI news",
    search_depth="basic",
    max_results=5
)

# Print results
print("\nSearch Results:\n")

for i, result in enumerate(response["results"], start=1):
    print(f"{i}. {result['title']}")
    print(f"URL: {result['url']}")
    print(f"Content: {result['content']}")
    print("-" * 50)