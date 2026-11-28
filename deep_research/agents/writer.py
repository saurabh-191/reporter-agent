from agents import Agent, OpenAIChatCompletionsModel
from pydantic import BaseModel, Field


class ReportData(BaseModel):
    short_summary: str = Field(
        description="A short 2-3 sentence summary of the findings."
    )
    markdown_report: str = Field(description="The final report in Markdown.")
    follow_up_questions: list[str] = Field(
        description="Suggested topics to research further."
    )


INSTRUCTIONS = """
You are a senior researcher writing a cohesive report. Use the original query and
the supplied research summaries to produce a comprehensive, detailed Markdown
report of at least 1000 words. Aim for 5-10 pages when the topic supports that
level of detail. Distinguish well-supported findings from uncertainty, and
retain source links found in the research.
"""


def create_writer_agent(model: OpenAIChatCompletionsModel) -> Agent:
    return Agent(
        name="Writer Agent",
        instructions=INSTRUCTIONS,
        model=model,
        output_type=ReportData,
    )
