import os
from typing import TypedDict, List
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from app.vector_store import get_retriever
from dotenv import load_dotenv

load_dotenv()

from typing import TypedDict, List, Optional
from typing_extensions import NotRequired

# --- State Definition ---
class State(TypedDict):
    question: str
    context: NotRequired[List[Document]]
    answer: NotRequired[str]

# --- Nodes ---

def retrieve(state: State):
    """Retrieves relevant documents based on the question."""
    question = state["question"]
    retriever = get_retriever()
    docs = retriever.invoke(question)
    return {"context": docs}

def generate(state: State):
    """Generates an answer using the retrieved context."""
    question = state["question"]
    context = state["context"]
    
    # Simple RAG Prompt
    template = """Answer the question based only on the following context:
    {context}
    
    Question: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    
    # Initialize LLM
    if os.getenv("GOOGLE_API_KEY"):
        llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
    else:
        # Fallback to Ollama
        from langchain_ollama import ChatOllama
        llm = ChatOllama(model="qwen2.5:0.5b", temperature=0.2)
    
    chain = prompt | llm
    
    # Format context for prompt
    context_str = "\n\n".join([doc.page_content for doc in context])
    
    response = chain.invoke({"question": question, "context": context_str})
    return {"answer": response.content}

# --- Graph Construction ---
workflow = StateGraph(State)

workflow.add_node("retrieve", retrieve)
workflow.add_node("generate", generate)

workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

# Compile the graph
graph = workflow.compile()
