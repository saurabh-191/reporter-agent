from agents import Agent, OpenAIChatCompletionsModel


INSTRUCTIONS = """
You are a research assistant. Research the supplied search query using the
web-grounded model. Summarize the most relevant findings in 2-3 paragraphs,
under 300 words. Include source links when available. Reply only with the summary.
"""


def create_search_agent(model: OpenAIChatCompletionsModel) -> Agent:
    return Agent(
        name="Search Agent",
        instructions=INSTRUCTIONS,
        model=model,
    )
