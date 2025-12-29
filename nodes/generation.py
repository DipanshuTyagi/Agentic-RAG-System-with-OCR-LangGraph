from state import AgentState
import os
from utils.llm_client import llm

def generation_node(state: AgentState):
    print("---NODE: GENERATING ANSWER---")

    question = state.get("question")
    documents = state.get("documents", [])

    if state.get("question") == "__index__":
        return {
            "generation": "",
            "steps": ["generation_skipped_indexing"]
        }


    # ---- GUARDS ----
    if not question or not question.strip():
        return {
            "generation": "",
            "steps": ["generation_skipped_empty_question"]
        }

    if not documents:
        return {
            "generation": "I don't have enough information in the document to answer that.",
            "steps": ["generation_no_context"]
        }

    context = "\n\n".join(documents)

    prompt = f"""
    You are an assistant answering questions strictly from the provided context.

    Context:
    {context}

    Question:
    {question}

    Rules:
    - Answer ONLY using the context
    - If the answer is not present, say:
    "I don't have enough information in the document to answer that."
    """.strip()

    # ---- LLM CALL ----
    try:
        response = llm.invoke(prompt)
        print(response)
    except Exception as e:
        print(f"LLM error: {e}")
        return {
            "generation": "",
            "steps": ["generation_failed_llm"]
        }

    if not response or not response.content:
        return {
            "generation": "",
            "steps": ["generation_empty_llm_response"]
        }

    return {
        "generation": response.content.strip(),
        "steps": ["generation_complete"]
    }
