import re
import os
from dotenv import load_dotenv

load_dotenv()

chunk_size = int(os.getenv("CHUNK_SIZE", "200"))
overlap = int(os.getenv("OVERLAP", "50"))

def split_by_headings(text):
    """
    Split a document into sections based on headings
    Returns a list of tuples: (heading, text)
    """
    pattern = r'(?:^|\n)([A-Z][A-Za-z0-9\s&,-]+)\n'
    parts = re.split(pattern, text)

    sections = []
    if parts[0].strip():
        sections.append(("Introduction", parts[0].strip()))
    
    for i in range(1, len(parts), 2):
        heading = parts[i].strip()
        content = parts[i+1].strip() if i+1 < len(parts) else ""
        if content:
            sections.append((heading, content))
    
    return sections

def chunk_section(heading, text):
    """
    Chunk a section with heading awareness
    Returns a list of text chunks with heading prefix
    """
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        chunk_words = words[start:start + chunk_size]
        chunk_text = f"{heading}\n{' '.join(chunk_words)}"
        chunks.append(chunk_text)
        start += chunk_size - overlap  # Move forward with overlap

    return chunks

def chunk_text(text):
    """
    Split full document into heading-aware chunks
    Returns a list of text chunks
    """
    sections = split_by_headings(text)
    all_chunks = []

    for heading, section_text in sections:
        chunks = chunk_section(heading, section_text)
        all_chunks.extend(chunks)
    
    return all_chunks