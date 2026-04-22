# first-claude-project

Interactive terminal chat using [LangGraph](https://github.com/langchain-ai/langgraph) and Anthropic Claude (via [langchain-anthropic](https://github.com/langchain-ai/langchain)).

## Setup

- Python 3.14+ (see `pyproject.toml`)
- [uv](https://docs.astral.sh/uv/) recommended

```bash
uv sync
cp .env.example .env
```

Add `ANTHROPIC_API_KEY` to a `.env` file in the project root (or export it in your environment). Optionally set `ANTHROPIC_MODEL` to override the default model.

## Run

```bash
uv run python main.py
```

Type `quit`, `exit`, or `q` to leave the chat.
