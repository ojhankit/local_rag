import os
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = "http://localhost:11434"
MODEL_NAME = os.getenv("OLLAMA_MODEL")
# print(MODEL_NAME)

def get_embedding(text):
    """
    Get embedding vector from Ollama
    """
    url = f"{OLLAMA_HOST}/api/embeddings"
    payload = {
        "model": MODEL_NAME,
        "prompt": text 
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()

    data = response.json()
    return data.get("embedding", [])

def chunk_embedding(chunks):
    """
    Get embeddings for list of chunks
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