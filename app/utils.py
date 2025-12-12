import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import tempfile

def process_file(file_content: bytes, filename: str) -> list[Document]:
    """
    Processes an uploaded file (PDF or Text) and returns a list of Document chunks.
    """
    file_ext = os.path.splitext(filename)[1].lower()
    
    # Create a temporary file to save the uploaded content
    with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as tmp_file:
        tmp_file.write(file_content)
        tmp_path = tmp_file.name

    try:
        documents = []
        if file_ext == ".pdf":
            loader = PyPDFLoader(tmp_path)
            documents = loader.load()
        elif file_ext == ".txt":
            loader = TextLoader(tmp_path)
            documents = loader.load()
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        # Split text
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            add_start_index=True
        )
        split_docs = text_splitter.split_documents(documents)
        return split_docs
        
    finally:
        # Clean up temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
