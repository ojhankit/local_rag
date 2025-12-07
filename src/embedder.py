import os
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = "http://localhost:11434"
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "nomic-embed-text")

def get_embedding(text):
    """
    Get embedding vector from Ollama
    Returns a list of floats representing the embedding
    """
    url = f"{OLLAMA_HOST}/api/embeddings"
    payload = {
        "model": EMBEDDING_MODEL,
        "prompt": text 
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        return data.get("embedding", [])
    except requests.exceptions.HTTPError as e:
        print(f"Error getting embedding: {e}")
        print(f"Response: {response.text}")
        print(f"Model: {EMBEDDING_MODEL}")
        raise

def embed(text):
    """
    Alias for get_embedding to match main script interface
    Returns embedding vector as list
    """
    return get_embedding(text)

def chunk_embedding(chunks):
    """
    Get embeddings for list of chunks
    Returns list of dicts with 'text' and 'embedding' keys
    """
    res = []
    for chunk in chunks:
        emb = get_embedding(chunk)
        res.append({
            "text": chunk,
            "embedding": emb
        })
    return res


if __name__ == "__main__":
    text = "Hello world from Ankit"
    emb = get_embedding(text)
    print("Length of embedding:", len(emb))
    print("First 10 values:", emb[:10])