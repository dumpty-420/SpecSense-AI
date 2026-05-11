import os
import requests
from dotenv import load_dotenv

load_dotenv()

SERPER_API_KEY = os.getenv("SERPER_API_KEY", "")


def internet_search(
    query: str = "best product deals India 2025", max_results: int = 3
) -> dict:
    """
    Search for related product news or deals using Serper API (Google Search).
    Falls back to empty results if API key is not configured.
    """
    if not SERPER_API_KEY:
        return {"results": [], "message": "SERPER_API_KEY not configured."}

    try:
        response = requests.post(
            "https://google.serper.dev/news",
            headers={
                "X-API-KEY": SERPER_API_KEY,
                "Content-Type": "application/json",
            },
            json={"q": query, "num": max_results},
            timeout=10,
        )
        data = response.json()
        results = []
        for item in data.get("news", [])[:max_results]:
            results.append(
                {
                    "title": item.get("title", ""),
                    "url": item.get("link", ""),
                    "snippet": item.get("snippet", ""),
                    "source": item.get("source", ""),
                }
            )
        return {"results": results}

    except Exception as e:
        return {"results": [], "message": f"Search failed: {str(e)}"}
