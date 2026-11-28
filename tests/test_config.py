import os
import unittest
from unittest.mock import patch

from deep_research.config import ConfigurationError, Settings


class SettingsTests(unittest.TestCase):
    def load_settings(self, **overrides: str) -> Settings:
        environment = {"OPENROUTER_API_KEY": "test-key", **overrides}
        with (
            patch("deep_research.config.load_dotenv"),
            patch.dict(os.environ, environment, clear=True),
        ):
            return Settings.from_env()

    def test_defaults_to_openrouter_free_model_and_web_search(self) -> None:
        settings = self.load_settings()

        self.assertEqual(settings.model, "openrouter/free")
        self.assertEqual(settings.search_model, "openrouter/free:online")
        self.assertEqual(settings.searches_count, 5)

    def test_requires_a_real_openrouter_api_key(self) -> None:
        for api_key in ("", "your-openrouter-api-key"):
            with self.subTest(api_key=api_key):
                with self.assertRaisesRegex(ConfigurationError, "Free models still require"):
                    self.load_settings(OPENROUTER_API_KEY=api_key)

    def test_custom_model_can_use_a_separate_search_model(self) -> None:
        settings = self.load_settings(
            OPENROUTER_MODEL="provider/research-model",
            OPENROUTER_SEARCH_MODEL="provider/search-model",
        )

        self.assertEqual(settings.model, "provider/research-model")
        self.assertEqual(settings.search_model, "provider/search-model:online")

    def test_rejects_non_positive_search_count(self) -> None:
        with self.assertRaises(ConfigurationError):
            self.load_settings(HOW_MANY_SEARCHES="0")


if __name__ == "__main__":
    unittest.main()
