# Deep Research

A Gradio app that takes a research question through a multi-agent workflow and displays a Markdown report. The workflow plans searches, gathers summaries, writes a report, and sends a completion notification.

## Project structure

```text
openai_agent_sdk/
├── app.py               # Main Gradio app with the styled interface
├── simple.py            # Minimal alternative Gradio interface
├── research_manager.py  # Coordinates planning, research, report writing, and delivery
├── planner_agent.py     # Produces a structured search plan
├── search_agent.py      # Produces summaries for planned searches
├── writer_agent.py      # Creates the final report and follow-up questions
├── email_agent.py       # Formats a report for notification delivery
├── messenger.py         # Pushover and SMTP delivery helpers
├── utility.py           # Configures the Gemini model through the OpenAI-compatible client
├── styles.py            # Main app's CSS, JavaScript, header, and example queries
├── requirements.txt     # Pinned dependencies exported by uv
├── .env                 # Local API keys and notification settings (not committed)
└── .venv/               # Local virtual environment (not committed)
```

## Requirements

- Python 3.10 or later
- [uv](https://docs.astral.sh/uv/)
- A Google AI Studio API key for the Gemini model used by the agents
- Pushover credentials for the default notification path

## Install and run with uv

The repository currently has a pinned `requirements.txt`, but no `pyproject.toml` or `uv.lock`. Use `uv pip` to install the existing requirements into a project virtual environment:

```bash
cd openai_agent_sdk
uv venv --python 3.12
uv pip install --python .venv/bin/python -r requirements.txt
uv run --python .venv/bin/python app.py
```

The app should be available at <http://127.0.0.1:7860>. Stop it with `Ctrl+C`.

On Windows PowerShell, use the Windows virtual-environment interpreter path:

```powershell
cd openai_agent_sdk
uv venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
uv run --python .venv\Scripts\python.exe app.py
```

To start the simpler interface instead, replace `app.py` with `simple.py`.

## Configure environment variables

Create a `.env` file in the project root. At minimum, add your Google API key:

```dotenv
GOOGLE_API_KEY=your_google_ai_studio_api_key
```

The default notification path uses Pushover, so add the credentials for your Pushover account and application:

```dotenv
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_application_token
```

`email_agent.py` currently sets `USE_EMAIL = False`, so notifications use Pushover by default. If you change it to `True`, configure the SMTP sender settings in `.env` as well:

```dotenv
EMAIL_ADDRESS=you@example.com
EMAIL_SMTP_SERVER=smtp.example.com
EMAIL_APP_PASSWORD=your_email_app_password
```

Keep `.env` private; do not commit API keys, passwords, or tokens.

## How the workflow runs

1. `app.py` (or `simple.py`) accepts a question through Gradio.
2. `ResearchManager` in `research_manager.py` asks the planner agent for a search plan.
3. The manager runs the search agent for each planned item concurrently. The current search agent has no external search tool configured, so it does not fetch live web results.
4. The writer agent combines the summaries into a report.
5. The email agent formats a notification, which is sent through the configured messenger.
6. The Markdown report is returned to the Gradio interface.

The model client and model name are configured in `utility.py`. Update that file if you want to use a different model or API provider.
