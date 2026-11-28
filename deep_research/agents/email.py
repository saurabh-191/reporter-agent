from agents import Agent, ModelSettings, OpenAIChatCompletionsModel, function_tool

from deep_research.config import Settings
from deep_research.services.notifications import send_email, send_push


INSTRUCTIONS = """
You are provided with a detailed research report. Use your tool once to deliver
the report, converting it into a clean, well-presented HTML email with an
appropriate subject line.
"""


def create_email_agent(
    model: OpenAIChatCompletionsModel,
    settings: Settings,
) -> Agent:
    @function_tool
    def send_email_tool(subject: str, text_body: str, html_body: str) -> str:
        """Deliver the report by email or the configured push notification service."""
        if settings.use_email:
            send_email(settings, subject, text_body, html_body)
        else:
            send_push(settings, f"Subject: {subject}\n\n{text_body}")
        return "Report notification sent successfully."

    return Agent(
        name="Email Agent",
        instructions=INSTRUCTIONS,
        tools=[send_email_tool],
        model=model,
        model_settings=ModelSettings(tool_choice="required"),
    )
