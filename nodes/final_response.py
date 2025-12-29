

from state import AgentState


def final_response_node(state: AgentState):

    if state.get("question") == "__index__":
        return {
            "final_answer": "",
            "steps": state.get("steps", []) + ["final_skipped_indexing"]
        }

    return {
        "final_answer": state.get("generation", ""),
        "steps": state.get("steps", []) + ["final_response"]
    }