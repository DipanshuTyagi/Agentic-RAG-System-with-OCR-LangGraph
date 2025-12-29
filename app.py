import os
import streamlit as st
from main import app as graph_app

# -------------------------------------------------
# Page setup
# -------------------------------------------------
st.set_page_config(page_title="Agentic Doc Chat", layout="wide")
st.title("📄 Agentic Doc Chat")

# -------------------------------------------------
# Session state initialization (ALWAYS at top)
# -------------------------------------------------
if "last_file_path" not in st.session_state:
    st.session_state.last_file_path = None

if "indexed" not in st.session_state:
    st.session_state.indexed = False

if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------------------------
# Document Upload & Indexing
# -------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload Document",
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded_file and not st.session_state.indexed:
    if st.button("Index Document"):
        with st.spinner("Running OCR and indexing document..."):

            os.makedirs("temp_docs", exist_ok=True)

            file_path = os.path.join("temp_docs", uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            st.session_state.last_file_path = file_path

            # ---- Run ingestion ONCE ----
            graph_app.invoke({
                "file_path": file_path,
                "question": "__index__",   # special marker
                "documents": [],
                "retries": 0,
                "steps": []
            })

            st.session_state.indexed = True
            st.success(f"Indexed document: {uploaded_file.name}")

# -------------------------------------------------
# Chat Interface
# -------------------------------------------------
if st.session_state.indexed:
    user_input = st.chat_input("Ask a question about the document")

    if user_input is not None:
        # User pressed Enter
        if not user_input.strip():
            # Enter pressed with empty input
            st.warning("Please enter a question before pressing Enter 🙂")

        else:
            # Valid input
            st.session_state.history.append({
                "role": "user",
                "content": user_input
            })

            with st.spinner("Agent is thinking..."):
                try:
                    result = graph_app.invoke({
                        "question": user_input,
                        "retries": 0,
                        "steps": [],
                        "generation": ""
                    })

                    answer = result.get("final_answer") 
                    # print(answer)
                    if answer and answer.strip():
                        st.session_state.history.append({
                            "role": "assistant",
                            "content": answer
                        })
                    else:
                        st.session_state.history.append({
                            "role": "assistant",
                            "content": "I don't have enough information in the document to answer that."
                        })

                except Exception as e:
                    st.session_state.history.append({
                        "role": "assistant",
                        "content": f"⚠️ Error: {e}"
                    })


# -------------------------------------------------
# Render Chat History
# -------------------------------------------------
for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
