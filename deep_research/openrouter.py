from agents import OpenAIChatCompletionsModel, set_tracing_disabled
from openai import AsyncOpenAI


class OpenRouter:
    def __init__(self, api_key: str) -> None:
        self._client = AsyncOpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
            default_headers={"X-OpenRouter-Title": "Deep Research"},
        )
        set_tracing_disabled(True)

    def model(self, model_name: str) -> OpenAIChatCompletionsModel:
        return OpenAIChatCompletionsModel(
            model=model_name,
            openai_client=self._client,
        )

    async def close(self) -> None:
        await self._client.close()
