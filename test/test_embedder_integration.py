import pytest
from src import embedder


@pytest.mark.integration
def test_real_embedding_from_ollama():
    """Check actual embedding is returned from Ollama."""

    text = "This is a test sentence for embedding."

    emb = embedder.get_embedding(text)

    # Should be a list
    assert isinstance(emb, list)

    # Should have float values
    assert all(isinstance(x, float) for x in emb)

    # Should have reasonable dimension (nomic-embed-text = 768)
    assert len(emb) > 10  
