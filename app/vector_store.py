import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

# Initialize Embeddings
if os.getenv("GOOGLE_API_KEY"):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
else:
    from langchain_ollama import OllamaEmbeddings
    # Using a standard lightweight embedding model for local use
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Initialize Vector Store (Persistent)
# This will create a 'chroma_db' directory in the current folder
vector_store = Chroma(
    collection_name="note_search",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

def add_documents(documents: list[Document]):
    """Adds a list of documents to the vector store."""
    if not documents:
        return
    vector_store.add_documents(documents)
    print(f"Added {len(documents)} documents to vector store.")

def get_retriever():
    """Returns the vector store retriever."""
    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 5}
    )
