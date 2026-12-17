import os
import tempfile
from fastapi import FastAPI, UploadFile, File, HTTPException
from app.ingest import ingest_pdf
from app.retrieval import hybrid_search
from app.graph_store import graph_store

app = FastAPI(title="ClaimGraph AI", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "neo4j_connected": graph_store.driver is not None}

@app.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file.")
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(await file.read())
            temp_path = tmp.name
        return ingest_pdf(temp_path)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {exc}")
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/search")
def search(q: str, limit: int = 5):
    if not q.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
    return hybrid_search(q, max(1, min(limit, 20)))

@app.get("/graph")
def graph():
    return graph_store.as_dict()
