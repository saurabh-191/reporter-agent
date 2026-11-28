# Reporter Agent

A Gradio chat application that plans web searches, researches them in parallel,
and generates a Markdown report. All language-model processing uses OpenRouter.
Searches use OpenRouter's web-search integration through the `:online` model
suffix by default.

## Setup

1. Install `uv` if it is not already available.
2. Sync dependencies and create the project virtual environment:

   ```powershell
   uv sync
   ```

   The project uses Python 3.12, selected by `.python-version`. `uv sync`
   creates `.venv` and installs the project dependencies.

3. Create an [OpenRouter API key](https://openrouter.ai/settings/keys), then copy
   `.env.example` to `.env` and replace `your-openrouter-api-key` with your key:

   ```powershell
   Copy-Item .env.example .env
   ```

   Edit `.env` locally. Do not share or commit your API key. OpenRouter requires
   a key for free models as well.
4. Configure email delivery, or set `USE_EMAIL=false` and provide Pushover
   credentials.
5. Start Reporter Agent:

   ```powershell
   uv run python app.py
   ```

Run tests with `uv run python -m unittest discover -s tests`.

`OPENROUTER_MODEL` defaults to OpenRouter's `openrouter/free` model router for
planning, writing, and notification formatting. `OPENROUTER_SEARCH_MODEL`
optionally selects a separate web-grounded model; by default, `:online` is
appended to `OPENROUTER_MODEL`. The model router selects free models, but
OpenRouter's web-search plugin may incur separate charges.

## Deploy to Render

1. Push this project to a GitHub repository. Keep `.env` out of Git; `.gitignore`
   already excludes it.
2. In Render, choose **New +** → **Blueprint**, connect the repository, and
   deploy the `render.yaml` Blueprint.
3. During setup, enter `OPENROUTER_API_KEY` and the SMTP settings when prompted.
   The provided Blueprint enables email delivery. For Gmail, use an app
   password rather than your account password.
4. Wait for the deploy to finish, then open the generated `onrender.com` URL.

The Blueprint installs dependencies from `uv.lock` and runs the app on Render's
provided `PORT`. The free web service may spin down after inactivity, and the
first request after that can take longer. OpenRouter free models still require
an API key; web search may incur separate charges.

To use Pushover instead of email, set `USE_EMAIL` to `false` in the Render
service environment and add `PUSHOVER_USER` and `PUSHOVER_TOKEN`.

## Project layout

- `app.py`: Gradio entry point
- `deep_research/config.py`: environment-backed application settings
- `deep_research/openrouter.py`: OpenRouter client and agent model adapter
- `deep_research/agents/`: planner, web research, report writer, and notifier
- `deep_research/services/`: notification integrations
- `deep_research/ui/`: Gradio styling and static presentation content
