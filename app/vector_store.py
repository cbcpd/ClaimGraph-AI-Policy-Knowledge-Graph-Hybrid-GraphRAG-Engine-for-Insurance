import chromadb
from chromadb.utils import embedding_functions
from app.config import settings

_client = chromadb.PersistentClient(path=settings.chroma_path)
_embedding = embedding_functions.DefaultEmbeddingFunction()
_collection = _client.get_or_create_collection(
    name=settings.collection_name, embedding_function=_embedding
)

def add_chunks(document_id: str, chunks: list[str]):
    if not chunks:
        return
    ids = [f"{document_id}-{i}" for i in range(len(chunks))]
    metadata = [{"document_id": document_id, "chunk": i} for i in range(len(chunks))]
    _collection.upsert(ids=ids, documents=chunks, metadatas=metadata)

def search_chunks(query: str, n_results: int = 5):
    result = _collection.query(query_texts=[query], n_results=n_results)
    docs = (result.get("documents") or [[]])[0]
    metas = (result.get("metadatas") or [[]])[0]
    distances = (result.get("distances") or [[]])[0]
    return [{"text": d, "metadata": m or {}, "distance": dist}
            for d, m, dist in zip(docs, metas, distances)]
