from collections.abc import AsyncIterator
import os

import gradio as gr
from deep_research.config import ConfigurationError
from deep_research.research_manager import ResearchManager
from deep_research.ui.styles import CSS, EXAMPLES, HEADER_HTML, JS


async def run(message: str, history: list[dict[str, object]]) -> AsyncIterator[str]:
    del history
    query = message.strip()
    if not query:
        yield "Enter a research question to get started."
        return

    try:
        manager = ResearchManager()
    except ConfigurationError as exc:
        yield f"Configuration error: {exc}"
        return

    async for status_update in manager.run(query):
        yield status_update


with gr.Blocks(title="Reporter Agent") as ui:
    gr.HTML(HEADER_HTML)
    gr.ChatInterface(
        fn=run,
        chatbot=gr.Chatbot(
            elem_id="dr-chatbot",
            height=620,
            layout="bubble",
            buttons=["copy", "copy_all"],
            placeholder="Ask a question and Reporter Agent will research it.",
        ),
        textbox=gr.Textbox(
            placeholder="What would you like Reporter Agent to investigate?",
            show_label=False,
            container=False,
            lines=2,
            max_lines=6,
            autofocus=True,
            elem_id="dr-query",
            submit_btn="Investigate",
            stop_btn="Stop",
        ),
        title=None,
        description="Each message starts a new web research investigation.",
        examples=EXAMPLES,
        examples_label="Try a research question",
        flagging_mode="never",
        show_progress="minimal",
    )


if __name__ == "__main__":
    ui.launch(
        css=CSS,
        js=JS,
        theme=gr.themes.Base(),
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "7860")),
    )
