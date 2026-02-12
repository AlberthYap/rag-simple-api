
# Simple RAG API (FastAPI + Qdrant)

This project is a small Retrieval-Augmented Generation (RAG) demo built with:

- FastAPI
- Qdrant (vector database)
- Sentence Transformers (embeddings)
- TinyLlama (local LLM)

The system retrieves relevant documents first, then generates answers grounded in those documents.

---

## Overview

The flow is straightforward:

1. Documents are embedded and stored in Qdrant.
2. A question is embedded.
3. Similar documents are retrieved using vector search.
4. Retrieved text is used as context for the LLM.
5. The LLM generates an answer based only on that context.

High-level flow:

```

Question
→ Embedding
→ Qdrant search
→ Context building
→ LLM
→ Structured JSON response

```

---

## Project Structure

```

app/
|--main.py            # FastAPI entrypoint
|--rag_service.py     # RAG orchestration logic
|--vector_store.py    # Qdrant interaction
|--embedding.py       # Embedding model
|--llm.py             # LLM loading + generation
|--schemas.py         # Request/response models
|--config.py          # Settings via .env
|--logger.py          # Logging setup

data/
|--documents.txt      # Example knowledge base

script/
|--ingest.py          # Script to load documents into Qdrant

|--docker-compose.yml
|--Dockerfile
|--requirements.txt

````

---

## Running the Project

### Option 1 — Run Everything with Docker (Recommended)

```bash
docker compose up -d --build
````

This starts:

* Qdrant at [http://localhost:6333](http://localhost:6333)
* API at [http://localhost:8000](http://localhost:8000)

Swagger UI:

```
http://localhost:8000/docs
```

After Swagger UI, update document with command:
```bash
docker compose exec api python -m script.ingest
```

> Note:
> The first run may take a few minutes because the LLM model will be downloaded.

---

### Option 2 — Run Locally Without Docker

Start Qdrant:

```bash
docker compose up -d qdrant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Ingest documents:

```bash
python -m script.ingest
```

Run API:

```bash
uvicorn app.main:app --reload
```

---

## API

### Health Check

```
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

---

### Ask a Question

```
POST /ask
```

Request:

```json
{
  "question": "What is Python?"
}
```

Example response:

```json
{
  "data": {
    "answer": "Python is a high-level programming language.",
    "sources": [
      {
        "text": "Python is a high-level, general-purpose programming language.",
        "score": 0.82
      }
    ]
  },
  "meta": {
    "retrieved_documents": 1,
    "model": "TinyLlama-1.1B-Chat",
    "processing_time_ms": 612
  }
}
```

* `data` contains the actual answer and source documents.
* `meta` contains runtime information.

---

## Configuration

Configuration is managed via `.env` using Pydantic Settings. 

You can copy the example file `.env.example` to `.env`:

```bash
cp .env.example .env
```

> The LLM is loaded at startup.
> If the model is invalid, the application will fail during startup (fail-fast behavior).

---

## Design Notes

* Vector search is handled by Qdrant.
* A similarity threshold is applied to filter weak matches.
* Context length is limited to avoid prompt overflow.
* Generation is deterministic (`do_sample=False`) for consistent answers.
* Response format separates business data and runtime metadata.

---

## Limitations

* Uses a small local LLM; response quality may be limited compared to larger hosted models.
* Retrieval is vector-only (no hybrid keyword search).
* No authentication or rate limiting.
