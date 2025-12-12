from fastapi import FastAPI, UploadFile, File, HTTPException
from langserve import add_routes
from app.chain import graph
from app.utils import process_file
from app.vector_store import add_documents
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Smart Notes Search API",
    version="1.0",
    description="A simple RAG API for searching and summarizing notes."
)

@app.post("/ingest")
async def ingest_file(file: UploadFile = File(...)):
    """
    Endpoint to upload and ingest a file (PDF or TXT) into the vector store.
    """
    try:
        content = await file.read()
        documents = process_file(content, file.filename)
        add_documents(documents)
        return {"message": f"Successfully ingested {file.filename}", "chunks": len(documents)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Add LangServe routes
add_routes(
    app,
    graph,
    path="/search",
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8081)
