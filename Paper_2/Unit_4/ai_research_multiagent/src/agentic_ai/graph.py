from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

from agentic_ai.researcher import researcher
from agentic_ai.summarizer import summarizer
from agentic_ai.reviewer import reviewer

class State(TypedDict):
    topic: str
    research: str
    summary: str
    review: str

def research_node(state: State):
    return {"research": researcher(state["topic"])}


def summary_node(state: State):
    return {"summary": summarizer(state["research"])}


def review_node(state: State):
    return {"review": reviewer(state["research"], state["summary"])}

builder = StateGraph(State)

builder.add_node("researcher", research_node)
builder.add_node("summarizer", summary_node)
builder.add_node("reviewer", review_node)


builder.add_edge(START, "researcher")
builder.add_edge("researcher", "summarizer")
builder.add_edge("summarizer", "reviewer")
builder.add_edge("reviewer", END)


app = builder.compile()