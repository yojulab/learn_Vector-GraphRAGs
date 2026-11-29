"""Ch.08 - 03: LangGraph Checkpointer(MemorySaver) 기반 멀티턴 상태 유지."""

from __future__ import annotations

from typing import Annotated, TypedDict

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages


class ChatState(TypedDict):
    messages: Annotated[list[dict[str, str]], add_messages]


def echo_memory_node(state: ChatState) -> ChatState:
    """Respond while referencing accumulated conversation turns."""
    turn_count = len(state["messages"])
    last_msg = state["messages"][-1]
    content = last_msg.content if hasattr(last_msg, "content") else last_msg.get("content", "")
    reply = {"role": "assistant", "content": f"[Turn {turn_count}] 수신됨: {content}"}
    return {"messages": [reply]}


def build_memory_graph():
    """Compile StateGraph with in-memory Checkpointer."""
    builder = StateGraph(ChatState)
    builder.add_node("respond", echo_memory_node)
    builder.add_edge(START, "respond")
    builder.add_edge("respond", END)
    return builder.compile(checkpointer=MemorySaver())


if __name__ == "__main__":
    app = build_memory_graph()
    thread_cfg = {"configurable": {"thread_id": "student_session_01"}}
    out1 = app.invoke({"messages": [{"role": "user", "content": "탄지로가 누구야?"}]}, config=thread_cfg)
    out2 = app.invoke({"messages": [{"role": "user", "content": "그의 여동생 이름은?"}]}, config=thread_cfg)
    print("Turn 1 count:", len(out1["messages"]))
    print("Turn 2 count:", len(out2["messages"]))
