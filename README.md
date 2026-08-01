# backend/

FastAPI application — the single owner of all business logic, data access, and AI orchestration. The frontend communicates with this layer exclusively through REST APIs.

## Internal Structure

| Path                        | Purpose                                                                 |
| --------------------------- | ----------------------------------------------------------------------- |
| `app/main.py`               | Application entry point (FastAPI app instance, startup wiring)          |
| `app/api/`                  | HTTP layer — versioned REST route definitions (`v1/routes/`)            |
| `app/core/`                 | Cross-cutting configuration: settings, security, logging, constants     |
| `app/models/`               | SQLAlchemy ORM models (database representation)                         |
| `app/schemas/`              | Pydantic schemas (request/response validation and serialization)        |
| `app/services/`             | Business logic layer — orchestrates repositories, AI, and RAG           |
| `app/repositories/`         | Data access layer — all database queries, isolated from business logic  |
| `app/utils/`                | Shared helpers (formatting, validators, common utilities)               |
| `app/ai/`                   | Gemini API integration: prompts, client, response parsing               |
| `app/rag/`                  | Retrieval layer: ChromaDB vector store, embeddings, retrieval pipeline  |
| `app/recommendation/`       | Recommendation engine: skin-type/age/concern/budget matching, routines, alternatives |
| `app/database/`             | Database session management, engine, base class                         |

## Conventions

- Routers in `api/` never contain business logic — they delegate to `services/`.
- `services/` never executes SQL directly — it uses `repositories/`.
- `schemas/` is the boundary contract: API input/output is validated with Pydantic.
- Dependencies are injected via FastAPI's dependency system.

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r ../requirements.txt
```
