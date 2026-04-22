"""Interactive LangGraph chat with one LLM node (Anthropic Claude Sonnet via langchain-anthropic)."""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END, START, MessagesState, StateGraph

load_dotenv()

# Latest Sonnet alias on the Anthropic API; override with ANTHROPIC_MODEL if needed.
_DEFAULT_MODEL = "claude-sonnet-4-6"

_llm: ChatAnthropic | None = None


def get_llm() -> ChatAnthropic:
    global _llm
    if _llm is None:
        model = os.environ.get("ANTHROPIC_MODEL", _DEFAULT_MODEL)
        _llm = ChatAnthropic(model=model, temperature=0.7)
    return _llm


def chat(state: MessagesState) -> dict:
    """Single chat node: call the LLM with the full message list."""
    messages = state["messages"]
    if not messages:
        return {
            "messages": [
                AIMessage(
                    content=f"Send a message to start. (Using Anthropic model `{os.environ.get('ANTHROPIC_MODEL', _DEFAULT_MODEL)}`.)"
                )
            ]
        }
    response = get_llm().invoke(messages)
    return {"messages": [response]}


def build_app():
    graph = StateGraph(MessagesState)
    graph.add_node("chat", chat)
    graph.add_edge(START, "chat")
    graph.add_edge("chat", END)
    return graph.compile()


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print(
            "Missing ANTHROPIC_API_KEY. Add it to your environment or a .env file.\n",
            file=sys.stderr,
        )
        sys.exit(1)

    app = build_app()
    messages: list = []

    model = os.environ.get("ANTHROPIC_MODEL", _DEFAULT_MODEL)
    print(
        "Interactive chat (Ctrl+C to exit). Commands: quit, exit, q\n"
        f"Model: {model}\n"
    )

    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not user_text:
            continue
        if user_text.lower() in ("quit", "exit", "q"):
            break

        messages.append(HumanMessage(content=user_text))
        result = app.invoke({"messages": messages})
        messages = result["messages"]

        last = messages[-1]
        print(f"Assistant: {last.content}\n")


if __name__ == "__main__":
    main()
