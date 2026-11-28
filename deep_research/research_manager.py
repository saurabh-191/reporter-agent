import asyncio
from collections.abc import AsyncIterator
from uuid import uuid4

from agents import Runner

from deep_research.agents.email import create_email_agent
from deep_research.agents.planner import (
    WebSearchItem,
    WebSearchPlan,
    create_planner_agent,
)
from deep_research.agents.search import create_search_agent
from deep_research.agents.writer import ReportData, create_writer_agent
from deep_research.config import Settings
from deep_research.openrouter import OpenRouter


class ResearchManager:
    def __init__(self) -> None:
        self.settings = Settings.from_env()
        self.openrouter = OpenRouter(self.settings.openrouter_api_key)
        model = self.openrouter.model(self.settings.model)
        search_model = self.openrouter.model(self.settings.search_model)
        self.planner_agent = create_planner_agent(
            model,
            self.settings.searches_count,
        )
        self.search_agent = create_search_agent(search_model)
        self.writer_agent = create_writer_agent(model)
        self.email_agent = create_email_agent(model, self.settings)

    async def run(self, query: str) -> AsyncIterator[str]:
        """Yield progress updates followed by the completed research report."""
        try:
            yield f"Starting research. Run ID: {uuid4()}"
            search_plan = await self.plan_searches(query)
            yield f"Searches planned, starting {len(search_plan.searches)} searches..."
            search_results = await self.perform_searches(search_plan)
            yield "Searches complete, writing report..."
            report = await self.write_report(query, search_results)
            yield "Report written, sending notification..."
            await self.send_notification(report)
            yield "Notification sent, research complete."
            yield report.markdown_report
        finally:
            await self.openrouter.close()

    async def plan_searches(self, query: str) -> WebSearchPlan:
        result = await Runner.run(self.planner_agent, f"Query: {query}")
        return result.final_output

    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        tasks = [self.search(item) for item in search_plan.searches]
        return await asyncio.gather(*tasks)

    async def search(self, item: WebSearchItem) -> str:
        input_message = (
            f"Search term: {item.query}\nReason for searching: {item.reason}"
        )
        result = await Runner.run(self.search_agent, input_message)
        return result.final_output

    async def write_report(
        self,
        query: str,
        search_results: list[str],
    ) -> ReportData:
        input_message = (
            f"Original query: {query}\nSummarized search results: {search_results}"
        )
        result = await Runner.run(self.writer_agent, input_message)
        return result.final_output

    async def send_notification(self, report: ReportData) -> None:
        await Runner.run(self.email_agent, report.markdown_report)
