# Fintech Support RAG Agent

An AI-powered banking support assistant that answers customer questions using retrieved DemoBank policy documents.

## Features

- Semantic search over banking policy documents.
- Vector storage and retrieval using PostgreSQL + pgvector.
- Context-grounded LLM responses.
- Guardrails against unsupported answers and prompt injection.
- Evaluation harness for retrieval quality, relevance, and faithfulness.
- React chat interface with conversation history.

## Tech Stack

- **Backend:** Python, FastAPI
- **Frontend:** React, Vite
- **Database:** PostgreSQL, pgvector, Neon
- **Embeddings:** FastEmbed (all-MiniLM-L6-v2)
- **LLM:** Free.ai API
- **Testing:** Pytest, Ruff, Mypy
- **Deployment:** Render, Vercel

## Architecture

1. Load and split policy documents into chunks.
2. Generate embeddings using FastEmbed.
3. Store chunks and embeddings in PostgreSQL.
4. Convert user questions into embeddings.
5. Retrieve relevant chunks using vector similarity search.
6. Generate answers using the retrieved context and LLM.
7. Return responses through FastAPI to the React frontend.

## Run Locally

### Backend

```bash
git clone https://github.com/Shubham185y/Support-RAG-Agent.git
cd Support-RAG-Agent

uv sync
uv run uvicorn app.main:app --reload
```

Backend: `http://localhost:8000`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`

### Environment Variables

Create a root `.env` file:

```env
DATABASE_URL=your_postgresql_connection_string
FREE_AI_API_KEY=your_api_key
FREE_AI_BASE_URL=https://api.free.ai/v1
FREE_AI_MODEL=auto
FRONTEND_URL=http://localhost:5173
ENVIRONMENT=development
DEBUG=true
```

Create `frontend/.env.local`:

```env
VITE_API_URL=http://localhost:8000
```

## API

**POST** `/api/v1/chat`

Request:

```json
{
  "question": "How long does debit card delivery take?"
}
```

Response:

```json
{
  "answer": "..."
}
```

Health check: `GET /health`

## Run Tests

```bash
uv run pytest tests -v --ignore=tests/test_llm.py --ignore=tests/test_rag_integration.py
uv run ruff check app tests evals
uv run mypy app evals
```

## Live Demo

- **Frontend:** https://support-rag-agent.vercel.app/
- **Backend:** https://support-rag-agent-d3dx.onrender.com/

## Repository

[GitHub – Support RAG Agent](https://github.com/Shubham185y/Support-RAG-Agent)