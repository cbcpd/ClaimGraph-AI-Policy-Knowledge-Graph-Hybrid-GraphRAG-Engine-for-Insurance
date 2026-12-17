from pathlib import Path
from uuid import uuid4
import fitz
from app.extraction import extract_policy
from app.graph_store import graph_store
from app.vector_store import add_chunks

def read_pdf(path: str) -> str:
    with fitz.open(path) as pdf:
        return "\n".join(page.get_text() for page in pdf)

def chunk_text(text: str, size: int = 900, overlap: int = 120) -> list[str]:
    chunks, start = [], 0
    while start < len(text):
        end = min(len(text), start + size)
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks

def ingest_pdf(path: str):
    text = read_pdf(path)
    extraction = extract_policy(text, Path(path).name)
    graph_store.add_extraction(extraction)
    chunks = chunk_text(text)
    document_id = str(uuid4())
    add_chunks(document_id, chunks)
    return {
        "document_id": document_id, "filename": Path(path).name,
        "chunks_indexed": len(chunks), "entities_extracted": len(extraction.entities),
        "relationships_extracted": len(extraction.relationships),
    }
