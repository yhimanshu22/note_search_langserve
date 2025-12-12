# 📚 Smart Notes Search + Summarizer

A Mini RAG (Retrieval-Augmented Generation) application that allows you to upload notes (PDF or Text), index them, and ask questions or get summaries using a clean web interface.

## 🚀 Features

-   **Document Ingestion**: Upload PDF or Text files.
-   **Vector Search**: Uses **ChromaDB** to store and retrieve relevant context.
-   **Intelligent Summarization**: Uses LLMs to generate answers based on your notes.
-   **Hybrid AI Support**:
    -   **Primary**: Google Gemini (`gemini-2.0-flash`) via `langchain-google-genai`.
    -   **Fallback**: Ollama (`qwen2.5:0.5b`) if no API key is provided.
-   **Interactive UI**: Built with **Streamlit**.
-   **API First**: Backend powered by **FastAPI** and **LangServe**.

## 🛠️ Tech Stack

-   **Backend**: FastAPI, LangServe, LangGraph
-   **Frontend**: Streamlit
-   **Database**: ChromaDB (Vector Store)
-   **LLM Orchestration**: LangChain
-   **Package Manager**: `uv`

## 📦 Installation

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone <repo-url>
    cd note_search
    ```

2.  **Install Dependencies** (using `uv` is recommended):
    ```bash
    uv pip install -r requirements.txt
    ```

3.  **Environment Setup**:
    -   Copy `.env.example` to `.env`:
        ```bash
        cp .env.example .env
        ```
    -   Add your `GOOGLE_API_KEY` to `.env`.
    -   *Note: If you leave `.env` empty or missing, the app will default to using Ollama (Local).*

## 🏃‍♂️ Usage

You need to run both the Backend and the Frontend terminals.

### 1. Start the Backend API
```bash
uv run uvicorn app.server:app --reload --port 8081
```
*The API will run at `http://localhost:8081`.*

### 2. Start the Frontend UI
```bash
uv run streamlit run client.py
```
*The UI will open at `http://localhost:8501`.*

## 🤖 Ollama Fallback (Local Mode)

If you don't have a Google API Key, ensure you have [Ollama](https://ollama.com/) installed and pull the required models:

```bash
ollama pull qwen2.5:0.5b
ollama pull nomic-embed-text
```

The app will automatically switch to these models if `GOOGLE_API_KEY` is not found.
