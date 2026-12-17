"""Chapter 3: Direct Tavily Search API integration using .env configuration."""

import os

from dotenv import load_dotenv
from tavily import TavilyClient


def main() -> None:
    load_dotenv()
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not found in environment or .env file")

    client = TavilyClient(api_key=api_key)
    response = client.search(
        query="Latest AI news",
        search_depth="basic",
        max_results=5,
    )

    print("\nSearch Results:\n")
    for idx, result in enumerate(response.get("results", []), start=1):
        print(f"{idx}. {result.get('title', 'Untitled')}")
        print(f"URL: {result.get('url', '')}")
        print(f"Content: {result.get('content', '')}")
        print("-" * 50)


if __name__ == "__main__":
    main()
