"""Ch.08 - 01: LangGraph State, Node, Edge 기본 패턴."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class SimpleState(TypedDict):
    text: str

def step_a(state: SimpleState) -> SimpleState:
    return {'text': state['text'] + ' -> NodeA'}

g = StateGraph(SimpleState)
g.add_node('a', step_a)
g.add_edge(START, 'a')
g.add_edge('a', END)
app = g.compile()
print(app.invoke({'text': 'Start'}))
