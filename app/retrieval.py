from app.vector_store import search_chunks
from app.graph_store import graph_store

def hybrid_search(query: str, limit: int = 5):
    semantic = search_chunks(query, n_results=limit)
    graph = graph_store.as_dict()
    q = query.lower()
    matches = [node for node in graph["nodes"]
               if q in node.get("name", "").lower()
               or node.get("name", "").lower() in q]
    return {"query": query, "semantic_results": semantic, "graph_matches": matches}
