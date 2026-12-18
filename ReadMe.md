To run separate obaservability with azire-phoenix install this package
uv pip install -U openai openai-agents
in separate terminal run uvx arize-phoenix serve
You need to import set_tracing_disabled from agents
set_tracing_disabled(True) at start of agent