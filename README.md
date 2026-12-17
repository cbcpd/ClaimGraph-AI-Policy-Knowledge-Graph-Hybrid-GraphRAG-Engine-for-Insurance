# ClaimGraph AI
## Policy Knowledge Graph & Hybrid GraphRAG Engine for Insurance

A portfolio-oriented MVP scaffold for extracting insurance-policy information, representing entities and relationships in Neo4j/NetworkX, indexing policy text in ChromaDB, and exposing retrieval APIs with FastAPI.

**Important:** The included extractor is a deterministic demo, not an LLM. It demonstrates schema-validated output and a replaceable extraction interface. Do not claim zero schema violations or retrieval improvements unless you have measured test results.

### Features
- Pydantic schemas for Policy, Clause, Exclusion, Endorsement, Claim, and Beneficiary entities.
- PDF text extraction with PyMuPDF and overlapping chunking.
- Demo extraction pipeline with validated Pydantic output.
- Neo4j persistence plus NetworkX graph representation/traversal.
- ChromaDB semantic indexing with its default local embedding function.
- Hybrid search endpoint combining semantic results and graph matches.
- FastAPI endpoints and pytest tests.

### Architecture
```text
Policy PDF -> PyMuPDF -> validated extraction -> Neo4j / NetworkX
                    \-> text chunks -> ChromaDB
                                      |
                         FastAPI hybrid search API
```

### Structure
```text
claimgraph-ai/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── extraction.py
│   ├── ingest.py
│   ├── graph_store.py
│   ├── vector_store.py
│   └── retrieval.py
├── tests/
├── data/
├── .env.example
├── docker-compose.yml
└── requirements.txt
```

### Quick start
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start Neo4j:
   ```bash
   docker compose up -d neo4j
   ```
   Neo4j Browser: http://localhost:7474. Local default credentials: `neo4j` / `claimgraphpassword`. Change them before any non-local use.
4. Copy `.env.example` to `.env` and adjust settings.
5. Start the API:
   ```bash
   uvicorn app.main:app --reload
   ```
6. Open http://localhost:8000/docs and upload a PDF to `POST /ingest`.

### Example requests
```bash
curl -X POST "http://localhost:8000/ingest" -F "file=@sample_policy.pdf"
curl "http://localhost:8000/search?q=What exclusions apply to accidental damage?"
curl "http://localhost:8000/graph"
```

### API
| Method | Route | Purpose |
|---|---|---|
| GET | `/health` | API and Neo4j status |
| POST | `/ingest` | Upload and process a PDF |
| GET | `/search?q=...` | Semantic retrieval plus graph matches |
| GET | `/graph` | Return in-memory graph nodes and edges |

### Next improvements
- Replace the demo extractor with an LLM structured-output adapter and Pydantic validation/retry logic.
- Capture page numbers, source spans, confidence, effective dates, and policy-version provenance.
- Implement robust entity resolution and multi-hop Cypher query templates.
- Add authentication, tenant isolation, audit logs, observability, and secure secret management.
- Build a labeled evaluation set and measure extraction precision/recall, retrieval quality, latency, and cost.
- Add integration tests against a real Neo4j instance and regression tests for temporal and multi-clause reasoning.

### Resume accuracy
Use claims you can demonstrate in a live walkthrough. Describe this package as an MVP/starter until you implement and benchmark the LLM extraction, multi-hop Cypher reasoning, and production-grade test coverage.
