from langchain_core.messages import AIMessage
from state import AgentState
from utils.llm_client import llm

def validator_node(state: AgentState):
    print("---NODE: VALIDATING---")

    if state.get("question") == "__index__":
        return {
            "is_hallucination": False,
            "retries": state.get("retries", 0),
            "steps": ["validation_skipped_indexing"]
        }

    generation = state.get("generation")
    documents = state.get("documents", [])
    retries = state.get("retries", 0)

    # ---- GUARD: nothing to validate ----
    if not generation or not generation.strip():
        return {
            "is_hallucination": False,
            "retries": retries,
            "steps": ["validate_skipped_no_generation"]
        }

    context = "\n\n".join(documents) if documents else ""

    prompt = f"""
            You are checking whether an answer is grounded in the provided context.

            Context:
            {context}

            Answer:
            {generation}

            Question:
            Is the answer strictly supported by the context?

            Reply with only YES or NO.
            """.strip()

    # ---- SAFE LLM CALL ----
    try:
        response = llm.invoke(prompt)
    except Exception as e:
        print(f"LLM ERROR: {e}")
        return {
            "is_hallucination": False,
            "retries": retries,
            "steps": ["validate_failed_llm_error"]
        }

    if not response or not isinstance(response, AIMessage) or not response.content:
        print("WARNING: Empty LLM response")
        return {
            "is_hallucination": False,
            "retries": retries,
            "steps": ["validate_failed_empty_response"]
        }

    score = response.content.strip().upper()

    if score not in {"YES", "NO"}:
        print(f"Unexpected validator output: {score}")
        return {
            "is_hallucination": False,
            "retries": retries,
            "steps": ["validate_failed_unexpected_output"]
        }

    # ---- UPDATE RETRIES ----
    is_hallucination = score == "NO"
    new_retries = retries + 1 if is_hallucination else retries

    return {
        "is_hallucination": is_hallucination,
        "retries": new_retries,
        "steps": ["validate_complete"]
    }
