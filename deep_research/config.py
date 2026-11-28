from dataclasses import dataclass
import os

from dotenv import load_dotenv


class ConfigurationError(ValueError):
    """Raised when required application configuration is missing or invalid."""


def _read_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default

    normalized = value.strip().lower()
    if normalized in {"true", "1", "yes", "on"}:
        return True
    if normalized in {"false", "0", "no", "off"}:
        return False
    raise ConfigurationError(f"{name} must be set to true or false.")


@dataclass(frozen=True)
class Settings:
    openrouter_api_key: str
    model: str
    search_model: str
    searches_count: int
    use_email: bool
    email_address: str | None
    email_smtp_server: str | None
    email_app_password: str | None
    pushover_user: str | None
    pushover_token: str | None

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()

        api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
        if not api_key or api_key.lower() == "your-openrouter-api-key":
            raise ConfigurationError(
                "OpenRouter API key is missing or still set to the example placeholder. "
                "Create a key at https://openrouter.ai/settings/keys, copy "
                ".env.example to .env, set OPENROUTER_API_KEY in .env, and restart "
                "the app. Free models still require an API key."
            )

        model = os.getenv("OPENROUTER_MODEL", "openrouter/free").strip()
        if not model:
            raise ConfigurationError("OPENROUTER_MODEL cannot be empty.")

        search_model = os.getenv("OPENROUTER_SEARCH_MODEL", "").strip()
        if not search_model:
            search_model = model
        if not search_model.endswith(":online"):
            search_model = f"{search_model}:online"

        try:
            searches_count = int(os.getenv("HOW_MANY_SEARCHES", "5"))
        except ValueError as exc:
            raise ConfigurationError("HOW_MANY_SEARCHES must be a positive integer.") from exc
        if searches_count < 1:
            raise ConfigurationError("HOW_MANY_SEARCHES must be a positive integer.")

        return cls(
            openrouter_api_key=api_key,
            model=model,
            search_model=search_model,
            searches_count=searches_count,
            use_email=_read_bool("USE_EMAIL", True),
            email_address=os.getenv("EMAIL_ADDRESS"),
            email_smtp_server=os.getenv("EMAIL_SMTP_SERVER"),
            email_app_password=os.getenv("EMAIL_APP_PASSWORD"),
            pushover_user=os.getenv("PUSHOVER_USER"),
            pushover_token=os.getenv("PUSHOVER_TOKEN"),
        )
