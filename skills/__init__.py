from skills.news_search import NewsSearchSkill
from skills.trending import TrendingTopicsSkill

# Registry of all available skills, keyed by skill name
SKILLS = {
    NewsSearchSkill.name: NewsSearchSkill(),
    TrendingTopicsSkill.name: TrendingTopicsSkill(),
}


def get_skill(name: str):
    """Return a skill instance by name, or None if not found."""
    return SKILLS.get(name)


def list_skills() -> list:
    """Return metadata for all registered skills."""
    return [{"name": s.name, "description": s.description} for s in SKILLS.values()]
