from fastapi import FastAPI, HTTPException

from skills import get_skill, list_skills

app = FastAPI()


@app.get("/")
def welcome():
    return {"message": "Welcome to the News Chatbot API!"}


@app.get("/skills")
def get_skills():
    """List all available skills."""
    return {"skills": list_skills()}


@app.get("/skills/{skill_name}")
def run_skill(skill_name: str, query: str = None, country: str = "us", limit: int = 5):
    """
    Execute a skill by name.

    - **news_search**: requires `query` param
    - **trending_topics**: optional `country` (default: us) and `limit` (default: 5)
    """
    skill = get_skill(skill_name)
    if skill is None:
        raise HTTPException(status_code=404, detail=f"Skill '{skill_name}' not found")

    kwargs = {"limit": limit}
    if skill_name == "news_search":
        if not query:
            raise HTTPException(
                status_code=400, detail="'query' parameter is required for news_search"
            )
        kwargs["query"] = query
    elif skill_name == "trending_topics":
        kwargs["country"] = country

    return skill.execute(**kwargs)


@app.get("/news")
def get_news(query: str):
    """
    Fetch news articles based on the user's query.
    Delegates to the news_search skill.
    """
    skill = get_skill("news_search")
    return skill.execute(query=query)
