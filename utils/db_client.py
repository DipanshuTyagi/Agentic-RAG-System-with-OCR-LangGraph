import chromadb
from langchain_huggingface import HuggingFaceEmbeddings
from config.settings import (
                        CHROMA_DB_PATH,
                        COLLECTION_NAME,
                        EMBEDDING_MODEL_NAME,
                    )


# -------------------------------------------------
# Embeddings (used for vector DB only)
# -------------------------------------------------
embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL_NAME
)

# -------------------------------------------------
# Chroma Vector DB
# -------------------------------------------------
chroma_client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)


collection = chroma_client.get_or_create_collection(
    name=COLLECTION_NAME
)
