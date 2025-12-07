import os
import requests
from dotenv import load_dotenv
from .embedder import embed

load_dotenv()

OLLAMA_HOST = "http://localhost:11434"
CHAT_MODEL = os.getenv("CHAT_MODEL", "llama3.1")

def retrieve(query, vector_store, k=3):
    """
    Retrieve k most relevant chunks for the query
    Returns list of text chunks
    """
    q_emb = embed(query)
    return vector_store.search(q_emb, k=k)

def chat(prompt, model=None):
    """
    Send prompt to Ollama chat endpoint
    Returns model's response as string
    """
    if model is None:
        model = CHAT_MODEL
    
    url = f"{OLLAMA_HOST}/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    
    try:
        r = requests.post(url, json=payload)
        r.raise_for_status()
        return r.json()["response"]
    except Exception as e:
        print(f"Error calling Ollama: {e}")
        print(f"Response: {r.text if 'r' in locals() else 'No response'}")
        raise

def build_prompt(query, context_chunks):
    """
    Build RAG prompt with context and query
    Returns formatted prompt string
    """
    context = "\n\n".join(context_chunks)

    return f"""Use ONLY the context below to answer the question.
If the answer is not in context, say "I don't know".

### CONTEXT
{context}

### QUESTION
{query}

### ANSWER
"""
    
def rag(query, vector_store, k=3):
    """
    Complete RAG pipeline: retrieve, build prompt, generate answer
    Returns generated answer string
    """
    retrieved = retrieve(query, vector_store, k=k)
    prompt = build_prompt(query, retrieved)
    return chat(prompt)