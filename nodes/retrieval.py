from state import AgentState
from utils.db_client import collection, embeddings

def retrieval_node(state: AgentState):
    """
    Queries the vector database for relevant context.
    """
    print("---NODE: RETRIEVING CONTEXT---")

    question = state.get("question")
    
    if state.get("question") == "__index__":
        return {
            "documents": [],
            "steps": ["retrieval_skipped_indexing"]
        }



    # ---- GUARD: question ----
    if not question or not question.strip():
        print("WARNING: Empty or missing question")
        return {
            "documents": [],
            "steps": ["retrieval_skipped_empty_question"]
        }

    # ---- EMBEDDING ----
    try:
        query_vector = embeddings.embed_query(question)
    except Exception as e:
        print(f"Embedding error: {e}")
        return {
            "documents": [],
            "steps": ["retrieval_failed_embedding"]
        }

    # ---- VECTOR SEARCH ----
    try:
        results = collection.query(
            query_embeddings=[query_vector],
            n_results=3
        )
    except Exception as e:
        print(f"Vector DB error: {e}")
        return {
            "documents": [],
            "steps": ["retrieval_failed_db"]
        }

    # ---- SAFE EXTRACTION ----
    documents = results.get("documents") or []

    retrieved_docs = documents[0] if documents and documents[0] else []

    if not retrieved_docs:
        print("WARNING: No relevant documents found")

    return {
        "documents": retrieved_docs,
        "steps": ["retrieval_success"]
    }
