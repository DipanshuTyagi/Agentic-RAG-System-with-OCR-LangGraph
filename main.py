from langgraph.graph import StateGraph, START, END
from nodes.final_response import final_response_node
from state import AgentState

from nodes.ingestion import ingestion_node
from nodes.retrieval import retrieval_node
from nodes.generation import generation_node
from nodes.validation import validator_node



# -------------------------------------------------
# Build LangGraph Workflow
# -------------------------------------------------
workflow = StateGraph(AgentState)

# Nodes
workflow.add_node("ingest", ingestion_node)
workflow.add_node("retrieve", retrieval_node)
workflow.add_node("generate", generation_node)
workflow.add_node("validate", validator_node)
workflow.add_node("final", final_response_node)

# Fixed Flow
workflow.add_edge(START, "ingest")
workflow.add_edge("ingest", "retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", "validate")

# -------------------------------------------------
# Conditional Retry Logic
# -------------------------------------------------
def router(state: AgentState):
    is_hallucination = state.get("is_hallucination", False)
    retries = state.get("retries", 0)

    if is_hallucination and retries < 2:
        return "generate"
    return "final"   # ✅ MUST route to final node      # validated → final response

workflow.add_conditional_edges("validate", router)

# End
workflow.add_edge("final", END)

# Compile app
app = workflow.compile()