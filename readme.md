# 📄 Agentic RAG System with OCR & LangGraph

## 📌 Project Overview

This project implements a **Retrieval-Augmented Generation (RAG)** system that enables users to **chat with document content**.  
It supports **OCR-based document ingestion**, **vector search**, and **LLM-based question answering**, orchestrated using an **agentic workflow built with LangGraph**.

The system is designed to reflect **real-world AI architecture**, emphasizing modularity, extensibility, and reliability.

---

## 🎯 Key Features

### 📄 Document Ingestion
- Supports PDFs and image-based documents
- OCR using **DeepSeek OCR**
- Mock OCR fallback for offline/testing scenarios

### ✂️ Text Processing
- Text cleaning and normalization
- Chunking for semantic retrieval

### 🧠 Vector Search
- HuggingFace embeddings
- Persistent storage with **ChromaDB**

### 🤖 Agentic RAG Pipeline (LangGraph)
- Retriever Agent
- Generator Agent (LLM)
- Validator Agent (hallucination detection)
- Final Response Agent
- Conditional retry loop on validation failure

### 💬 Streamlit Chat Interface
- Document upload and indexing
- Conversational question answering

### 🔁 Factory Pattern
- Pluggable OCR providers (**DeepSeek / Mock**)
- Pluggable LLM providers (**Gemini / OpenAI**)

---

## 🏗️ System Architecture Overview

The following diagram illustrates the end-to-end architecture of the system, covering both **indexing** and **question-answering** flows.

<p align="center">
  <img src="data/System_architecture_overview.png" alt="System Architecture Overview" width="900"/>
</p>

### Architecture Highlights
- Streamlit Web App for upload and chat
- OCR Ingestion Agent (DeepSeek or Mock OCR)
- Text Cleaning & Chunking
- Embedding Model + ChromaDB (persistent vector store)
- LangGraph Agentic Pipeline  
  - Retriever → Generator → Validator → Final Response  
  - Retry loop on hallucination detection
- Configuration via `.env`
- Factory Pattern for OCR and LLM abstraction

---

## 🧩 Project Structure

```text
project/
│
├── app.py                    # Streamlit UI
├── main.py                   # LangGraph workflow
├── state.py                  # AgentState definition
│
├── nodes/
│   ├── ingestion.py          # OCR ingestion agent
│   ├── retrieval.py          # Retriever agent
│   ├── generation.py         # LLM generation agent
│   ├── validation.py         # Validator agent
│   └── final_response.py     # Final response agent
│
├── utils/
│   ├── db_client.py          # Vector DB + embeddings
│   ├── llm_client.py         # LLM factory
│   └── ocr_client.py         # OCR factory
│
├── config/
│   └── settings.py           # Configuration constants
│
├── data/
│   ├── mock_ocr/
│   |    └── pdf_ocr.txt       # Mock OCR sample text
│   └── System_architecture_overview.png
|
├── .env.example
├── requirements.txt
└── README.md

```


## 🔧 Technologies Used

The project is built using the following technologies and libraries:

- Python 3.10+ – Core programming language

- LangGraph – Agentic workflow orchestration

- LangChain – LLM and embedding abstractions

- Google Gemini / OpenAI – Large Language Models (pluggable)

- DeepSeek OCR – OCR-based text extraction

- Mock OCR – TXT-based OCR fallback for testing

- ChromaDB – Persistent vector database

- HuggingFace Embeddings – Semantic embeddings generation

- Streamlit – Web-based user interface

- Factory Design Pattern – For OCR and LLM provider abstraction

- dotenv – Environment variable management

## ▶️ How to Run the Project
Follow the steps below to set up and run the project locally.

### 1️⃣ Prerequisites
Ensure you have the following installed:

- Python 3.10 or higher
- pip
- Git


### 2️⃣ Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 3️⃣ Create and Activate a Virtual Environment
```bash
python -m venv .venv
```

#### Activate the environment:

##### Windows
```bash
.venv\Scripts\activate
```

##### Linux / macOS

```bash 
source .venv/bin/activate
```

### 4️⃣ Install Dependencies
```bash 
pip install -r requirements.txt
```



### 5️⃣ Configure Environment Variables
```bash 
cp .env.example .env
```


##### Minimal setup (Mock OCR + Gemini LLM)

```env 
LLM_PROVIDER=gemini
GOOGLE_API_KEY=your_google_api_key
OCR_PROVIDER=mock
```
##### Enable DeepSeek OCR (optional)


```env 
OCR_PROVIDER=deepseek
DEEPSEEK_API_KEY=your_deepseek_api_key
DEEPSEEK_OCR_ENDPOINT=https://api.deepseek.com/ocr
```

### 6️⃣ Configuration Validation

The application validates configuration automatically at startup.
If required variables are missing or invalid, the app will fail fast with a clear error message.


### 7️⃣ Run the Application

```bash
streamlit run app.py
```

Open your browser and navigate to:

```bash
http://localhost:8501
```

### 8️⃣ Index a Document

- Upload a document (PDF, image, or mock OCR .txt file)

- Click Index Document

- OCR, text processing, embedding, and vector storage run once


### 9️⃣ Ask Questions

After indexing, you can ask questions such as:

```text
What is this document about?
Who authored the report?
What key sections are discussed?
```

The system retrieves relevant context, generates an answer using the LLM, validates it, and returns a grounded response.