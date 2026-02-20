import requests
from typing import Any, Dict

from skills.base import Skill

NEWS_API_KEY = "cf770cba8f414cd4b116fd6da62e75f2"
NEWS_API_URL = "https://newsapi.org/v2/top-headlines"


class TrendingTopicsSkill(Skill):
    """Skill to fetch top trending news headlines."""

    name = "trending_topics"
    description = "Get the latest top headlines and trending news topics"

    def execute(self, country: str = "us", limit: int = 5) -> Dict[str, Any]:
        params = {
            "country": country,
            "apiKey": NEWS_API_KEY,
        }
        response = requests.get(NEWS_API_URL, params=params)
        data = response.json()

        if "articles" in data:
            return {"articles": data["articles"][:limit]}

        return {"error": "Could not fetch trending topics"}
