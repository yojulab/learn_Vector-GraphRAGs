"""Ch.09 - 03: VectorRAG v2 (Metadata Filter + LangGraph CRAG Self-Correction, 한글 출력)."""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path
from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph


def _load_v1():
    spec = importlib.util.spec_from_file_location(
        "v1",
        Path(__file__).resolve().parent / "02_vectorrag_v1_baseline.py",
    )
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class CRAGState(TypedDict):
    question: str
    episode_filter: int | None
    docs: list[dict]
    grade: str
    retries: int
    answer: str


def extract_metadata_filter(state: CRAGState) -> CRAGState:
    """질의 내 'N화' 메타데이터 필터 추출."""
    m = re.search(r"(\d+)\s*화", state["question"])
    ep_num = int(m.group(1)) if m else None
    return {**state, "episode_filter": ep_num}


def retrieve_with_filter(state: CRAGState, retriever) -> CRAGState:
    """메타데이터 필터가 있을 경우 해당 에피소드 청크로 우선 제한."""
    res = retriever.query(state["question"], top_k=8)
    docs = res["contexts"]
    if state["episode_filter"] is not None:
        filtered = [c for c in retriever.chunks if c["episode_num"] == state["episode_filter"]]
        if filtered:
            docs = filtered
    return {**state, "docs": docs}


def grade_documents(state: CRAGState) -> CRAGState:
    """검색된 문서 적합성 평가."""
    grade = "relevant" if state["docs"] else "irrelevant"
    return {**state, "grade": grade}


def rewrite_query(state: CRAGState) -> CRAGState:
    """재검색 시 질의 확장 및 필터 완화."""
    return {
        **state,
        "question": state["question"].replace("?", "").strip() + " 에피소드",
        "episode_filter": None,
        "retries": state["retries"] + 1,
    }


def generate_answer(state: CRAGState) -> CRAGState:
    """한글 기반 v2 CRAG 최종 응답 생성."""
    if not state["docs"]:
        return {**state, "answer": "[v2 CRAG] 제공된 데이터셋에서 근거를 찾지 못했습니다."}
    top = state["docs"][0]
    filter_note = f"필터={state['episode_filter']}화" if state["episode_filter"] else "전체 탐색"
    return {
        **state,
        "answer": f"[v2 CRAG | {filter_note} | 등급={state['grade']}] {top['title_ko']}: {top['summary_ko']}",
    }


def decide_next(state: CRAGState) -> Literal["generate", "rewrite"]:
    if state["grade"] == "relevant" or state["retries"] >= 1:
        return "generate"
    return "rewrite"


def build_v2_crag_agent():
    v1_mod = _load_v1()
    retriever = v1_mod.VectorRAGBaselineV1()

    builder = StateGraph(CRAGState)
    builder.add_node("extract_filter", extract_metadata_filter)
    builder.add_node("retrieve", lambda s: retrieve_with_filter(s, retriever))
    builder.add_node("grade", grade_documents)
    builder.add_node("rewrite", rewrite_query)
    builder.add_node("generate", generate_answer)

    builder.add_edge(START, "extract_filter")
    builder.add_edge("extract_filter", "retrieve")
    builder.add_edge("retrieve", "grade")
    builder.add_conditional_edges("grade", decide_next, {"generate": "generate", "rewrite": "rewrite"})
    builder.add_edge("rewrite", "retrieve")
    builder.add_edge("generate", END)
    return builder.compile()


if __name__ == "__main__":
    agent = build_v2_crag_agent()
    out = agent.invoke(
        {"question": "1화 탄지로", "episode_filter": None, "docs": [], "grade": "", "retries": 0, "answer": ""}
    )
    print(out["answer"])
