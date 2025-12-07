from src.load_data import load_txt_files
from src.chunker import chunk_text
from src.embedder import embed
from src.vectorstore import VectorStore
from src.pipeline import rag
import numpy as np

# 1. Load documents
print("Loading documents...")
docs = load_txt_files()
print(f"Loaded {len(docs)} documents")

# 2. Chunk
print("Chunking documents...")
all_chunks = []
for d in docs:
    all_chunks.extend(chunk_text(d))
print(f"Created {len(all_chunks)} chunks")

# 3. Embed all chunks
print("Embedding chunks...")
embeddings = [embed(c) for c in all_chunks]
dim = len(embeddings[0])
print(f"Embedding dimension: {dim}")

# 4. Create vector store
print("Building vector store...")
vs = VectorStore(dim)

for emb, chunk in zip(embeddings, all_chunks):
    vs.add(emb, chunk)
print("Vector store ready!")

# 5. Query
print("\n" + "="*50)
print("RAG System Ready! Ask questions about your documents.")
print("="*50 + "\n")

while True:
    query = input("Ask: ")
    if query.lower() in ['quit', 'exit', 'q']:
        print("Goodbye!")
        break
    print("\nANSWER:", rag(query, vs), "\n")