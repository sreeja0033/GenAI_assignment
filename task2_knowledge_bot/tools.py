# task2_knowledge_bot/tools.py

import wikipedia
from duckduckgo_search import DDGS


def wikipedia_search(query: str) -> str:
    """
    Get a short summary from Wikipedia for the given query.
    Uses 2-3 sentences, returns a fallback message if not found.
    """
    try:
        return wikipedia.summary(query, sentences=3)
    except Exception as e:
        return f"I could not find a clear Wikipedia summary for '{query}'. Error: {e}"


def duckduckgo_search(query: str) -> str:
    """
    Use DuckDuckGo search to get a short snippet for the query.
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
        if not results:
            return f"No DuckDuckGo results found for '{query}'."
        lines = []
        for r in results:
            title = r.get("title", "No title")
            snippet = r.get("body", "")
            lines.append(f"- {title}: {snippet}")
        return "\n".join(lines)
    except Exception as e:
        return f"Search failed for '{query}'. Error: {e}"
