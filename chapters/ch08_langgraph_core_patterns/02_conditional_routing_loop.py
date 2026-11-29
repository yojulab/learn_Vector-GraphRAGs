"""Ch.08 - 02: LangGraph StateGraph 조건부 라우팅 및 순환 루프(Conditional Edge) 구현."""

from __future__ import annotations

from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph


class AgentLoopState(TypedDict):
    query: str
    route: str
    attempts: int
    max_attempts: int
    context_found: bool
    answer: str


def classify_route(state: AgentLoopState) -> AgentLoopState:
    """Classify query intent into vector, graph, or abstain."""
    q = state["query"]
    if "2026년" in q or "서울" in q:
        route = "abstain"
    elif any(kw in q for kw in ("관계", "스승", "제자", "몇 명", "집계")):
        route = "graph"
    else:
        route = "vector"
    return {**state, "route": route}


def retrieve_node(state: AgentLoopState) -> AgentLoopState:
    """Simulate retrieval attempt with retry counter."""
    attempts = state["attempts"] + 1
    found = attempts >= 1 and state["route"] != "abstain"
    return {**state, "attempts": attempts, "context_found": found}


def rewrite_query_node(state: AgentLoopState) -> AgentLoopState:
    """Rewrite query when retrieval yields insufficient context."""
    return {**state, "query": f"[rewritten] {state['query']}"}


def generate_node(state: AgentLoopState) -> AgentLoopState:
    """Produce final response based on route."""
    if state["route"] == "abstain":
        ans = "제공된 데이터셋에 근거가 없어 답변할 수 없습니다."
    else:
        ans = f"[{state['route']}] 경로로 {state['attempts']}회 탐색 후 생성된 답변입니다."
    return {**state, "answer": ans}


def route_after_retrieval(state: AgentLoopState) -> Literal["generate", "rewrite"]:
    """Decide whether to generate or loop back to query rewrite."""
    if state["context_found"] or state["attempts"] >= state["max_attempts"]:
        return "generate"
    return "rewrite"


def build_routing_graph():
    """Build and compile LangGraph StateGraph with conditional loop."""
    builder = StateGraph(AgentLoopState)
    builder.add_node("classify", classify_route)
    builder.add_node("retrieve", retrieve_node)
    builder.add_node("rewrite", rewrite_query_node)
    builder.add_node("generate", generate_node)

    builder.add_edge(START, "classify")
    builder.add_edge("classify", "retrieve")
    builder.add_conditional_edges(
        "retrieve",
        route_after_retrieval,
        {"generate": "generate", "rewrite": "rewrite"},
    )
    builder.add_edge("rewrite", "retrieve")
    builder.add_edge("generate", END)
    return builder.compile()


if __name__ == "__main__":
    graph = build_routing_graph()
    res = graph.invoke(
        {
            "query": "탄지로의 스승 우로코다키의 또 다른 제자는?",
            "route": "",
            "attempts": 0,
            "max_attempts": 2,
            "context_found": False,
            "answer": "",
        }
    )
    print("Final State:", res)
