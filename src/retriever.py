from embedder import embed

def retrieve(query, vector_store, k=3):
    q_emb = embed(query)
    return vector_store.search(q_emb, k=k)
