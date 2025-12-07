import faiss
import numpy as np

class VectorStore:
    """
    FAISS-based vector store for semantic search
    """
    def __init__(self, dim):
        """
        Initialize vector store with given embedding dimension
        """
        self.index = faiss.IndexFlatL2(dim)
        self.text_chunks = []

    def add(self, embedding, text):
        """
        Add an embedding and its corresponding text to the store
        """
        emb_array = np.array([embedding], dtype=np.float32)
        self.index.add(emb_array)
        self.text_chunks.append(text)

    def search(self, query_emb, k=3):
        """
        Search for k nearest neighbors to query embedding
        Returns list of text chunks
        """
        query_array = np.array([query_emb], dtype=np.float32)
        D, I = self.index.search(query_array, k)
        return [self.text_chunks[i] for i in I[0]]
    
    def size(self):
        """
        Return number of vectors in the store
        """
        return len(self.text_chunks)