import os
from uuid import uuid4
from config.settings import OCR_PROVIDER
from state import AgentState
from utils.db_client import collection
from utils.ocr_client import OCRFactory, chunk_text

def ingestion_node(state: AgentState):
    print("---NODE: OCR INGESTION---")

    file_path = state.get("file_path")
    # skip ingestion during chat
    if state.get("question") != "__index__":
        return {
            "documents": [],
            "steps": ["ocr_skipped_chat"]
        }

    # ---- OCR ----
    try:
        ocr_client = OCRFactory.create(OCR_PROVIDER)
        # mock ocr file path 
        extracted_text = ocr_client.extract_text('data//mock_ocr//pdf_ocr.txt')
        print(len(extracted_text))
    except Exception as e:
        print(f"OCR ERROR: {e}")
        return {
            "documents": [],
            "steps": ["ocr_failed_exception"]
        }

    if not extracted_text or not extracted_text.strip():
        print("WARNING: OCR returned empty text")
        return {
            "documents": [],
            "steps": ["ocr_empty_result"]
        }

    # ---- CHROMA INGEST ----
    file_id = f"{os.path.basename(file_path)}::{uuid4().hex}"

    try:
        chunks = chunk_text(extracted_text)

        collection.add(
            documents=chunks,
            ids=[f"{file_id}_{i}" for i in range(len(chunks))]
        )
    except Exception as e:
        print(f"Vector DB ingest error: {e}")
        return {
            "documents": [],
            "steps": ["ocr_failed_vector_db"]
        }

    print(f"Successfully indexed: {file_id}")

    return {
        "documents": [extracted_text],
        "steps": ["ocr_complete"]
    }
