from langgraph.graph import StateGraph, END

from state import DMState
from nodes import (
    fetch_profile,
    generate_dm
)

from prompt import build_prompt

workflow = StateGraph(DMState)

workflow.add_node("fetch_profile", fetch_profile)
workflow.add_node("build_prompt", build_prompt)
workflow.add_node("generate_dm", generate_dm)

workflow.set_entry_point("fetch_profile")

workflow.add_edge("fetch_profile", "build_prompt")
workflow.add_edge("build_prompt", "generate_dm")
workflow.add_edge("generate_dm", END)

graph = workflow.compile()