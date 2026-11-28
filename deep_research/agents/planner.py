from agents import Agent, OpenAIChatCompletionsModel
from pydantic import BaseModel, Field


class WebSearchItem(BaseModel):
    reason: str = Field(description="Why this search is important to the query.")
    query: str = Field(description="The web search query.")


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(
        description="Web searches that together can answer the research query."
    )


def create_planner_agent(
    model: OpenAIChatCompletionsModel,
    searches_count: int,
) -> Agent:
    instructions = f"""
You are a research assistant. Given a user query, create exactly {searches_count}
distinct web searches that together will best answer it. Return concise, useful
queries and explain briefly why each search matters.
"""
    return Agent(
        name="Planner Agent",
        instructions=instructions,
        model=model,
        output_type=WebSearchPlan,
    )
