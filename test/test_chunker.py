import pytest
import os
from src import chunker
from dotenv import load_dotenv

load_dotenv()

chunk_size = int(os.getenv("CHUNK_SIZE"))
overlap = int(os.getenv("OVERLAP"))

def test_split_by_headings_basic():
    text = """Intro text before heading.
Geography and Climate
This is the geography section.
History and Culture
This is the history section."""

    sections = chunker.split_by_headings(text)
    
    assert len(sections) == 3
    assert sections[0][0] == "Introduction"
    assert "Intro text" in sections[0][1]
    assert sections[1][0] == "Geography and Climate"
    assert "geography section" in sections[1][1]
    assert sections[2][0] == "History and Culture"
    assert "history section" in sections[2][1]


def test_chunk_section_size_and_overlap():
    heading = "Test Heading"
    text = "word " * 100  # 100 words

    chunks = chunker.chunk_section(heading, text)

    # Each chunk should start with heading
    for c in chunks:
        assert c.startswith(heading)

    # Number of chunks
    expected_chunks = ((100 - chunk_size) // (chunk_size - overlap)) + 1  # formula: ceil((total - chunk_size)/(chunk_size-overlap)) +1
    assert len(chunks) == expected_chunks


def test_chunk_document_combined():
    text = """Intro text before heading.
Geography
A B C D E F G H I J K L M N O P Q R S T
History
1 2 3 4 5 6 7 8 9 10"""

    chunks = chunker.chunk_document(text)
    
    # Check chunks contain headings
    assert any("Introduction" in c for c in chunks)
    assert any("Geography" in c for c in chunks)
    assert any("History" in c for c in chunks)
    
    # Check no chunk is empty
    for c in chunks:
        assert len(c.strip()) > 0
