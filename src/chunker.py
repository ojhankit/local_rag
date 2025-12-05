import re
import os
from dotenv import load_dotenv

load_dotenv()

chunk_size = int(os.getenv("CHUNK_SIZE"))
overlap = int(os.getenv("OVERLAP"))

def split_by_headings(text) -> tuple: 
    """
    Docstring for split_by_headings
    Split a doc into sections based on headings
    returns a list of tuples: (heading, text)
    :param text: Description
    """
    pattern = r'(?:^|\n)([A-Z][A-Za-z0-9\s&,-]+)\n'
    parts = re.split(pattern, text)

    sections = []
    if parts[0].strip():
        sections.append(("Introduction", parts[0].strip()))
    
    for i in range(1, len(parts), 2):
        heading = parts[i].strip()
        content = parts[i+1].strip()
        sections.append((heading, content))
    
    return sections

def chunk_section(heading, text):
    """
    Docstring for chunk_section
    
    :param heading: Description
    :param text: Description
    """
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        chunk_words = words[start:start + chunk_size]
        chunk_text = f"{heading}\n{' '.join(chunk_words)}"
        chunks.append(chunk_text)
        start += chunk_size - overlap  # move forward with overlap

    return chunks

def chunk_document(text) -> list:
    """
    Docstring for chunk_document
    Split full document into heading-aware chunks
    :param text: Description
    :param chunk_size: Description
    :param overlap: Description
    """

    sections = split_by_headings(text)
    all_chunks = []

    for heading, section_text in sections:
        chunks = chunk_section(heading, section_text)
        all_chunks.extend(chunks)
    return all_chunks