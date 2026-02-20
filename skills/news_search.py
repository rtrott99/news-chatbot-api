import requests
from typing import Any, Dict

from skills.base import Skill

NEWS_API_KEY = "cf770cba8f414cd4b116fd6da62e75f2"
NEWS_API_URL = "https://newsapi.org/v2/everything"


class NewsSearchSkill(Skill):
    """Skill to search for news articles based on a query."""

    name = "news_search"
    description = "Search for news articles based on a keyword or phrase"

    def execute(self, query: str, limit: int = 5) -> Dict[str, Any]:
        params = {
            "q": query,
            "apiKey": NEWS_API_KEY,
            "language": "en",
            "sortBy": "publishedAt",
        }
        response = requests.get(NEWS_API_URL, params=params)
        data = response.json()

        if "articles" in data:
            return {"articles": data["articles"][:limit]}

        return {"error": "Could not fetch news"}
