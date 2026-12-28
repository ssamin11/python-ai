# Student Progress — AI Engineering & ATLAS (Builder-First Track)

## Profile Summary
- **Background:** BE in ICT, ~4 years software engineering (C#, .NET Core, Dapper, SQL, PostgreSQL, REST APIs). Basic JS/TS/React.
- **Learning Strategy:** **Just-in-Time / Builder-First** — no dry textbook marathons. Every concept (Python, Math, ML, DL) is learned *inside* a real, runnable AI artifact that progressively evolves into **ATLAS**.
- **End Goal:** Independent AI Engineer capable of designing and building **ATLAS** (personal intelligence engine with ingestion, entity extraction, knowledge graph, temporal tracking, and investigative querying).

---

## Current Status
- **Current Sprint:** Sprint 2 — Structured Intelligence Extractor (LLM + Pydantic + JSON)
- **Status:** Sprint 1 **COMPLETED**! Ready to start Sprint 2.
- **Next Build:** Feed raw notes/articles into Gemini and extract typed entities, facts, and timestamps as validated JSON using **Pydantic** (Python's C# DTO + DataAnnotations).

---

## Builder-First Curriculum (Each Sprint Ships Something Real)

| Sprint | What You Build (Real Artifact) | Fundamentals Learned *Just-in-Time* |
| --- | --- | --- |
| **Sprint 1** | **ATLAS v0.1 — Local Semantic Search CLI** | Python collections, functions, files, JSON, `venv`/`pip`, type hints + Vectors, dot product, norms, cosine similarity |
| **Sprint 2** | **Structured Intelligence Extractor (LLM API / Ollama)** | Async/await, HTTP APIs, Pydantic, structured outputs, error handling, prompt engineering, retries, decorators |
| **Sprint 3** | **ATLAS v0.2 — Real RAG Engine with Citations** | Chunking, hybrid search (BM25 + vector), reranking, PostgreSQL + `pgvector`, evaluation, hallucination checks |
| **Sprint 4** | **Classical ML Pipeline — Predict & Classify** | NumPy, Pandas, EDA, leakage, train/val/test, cross-validation, linear/logistic regression, trees, XGBoost, metrics, probability/MLE |
| **Sprint 5** | **Neural Network & Attention From Scratch** | Calculus, chain rule, gradients, backprop math, PyTorch, autograd, optimizers, self-attention & Transformer mechanics |
| **Sprint 6** | **ATLAS v0.3 — Knowledge Graph & Entity Resolution** | Graph theory (BFS/DFS, centrality, PageRank), NER, relation extraction, Neo4j or Postgres graph modeling, temporal edges, provenance |
| **Sprint 7** | **ATLAS v0.4 — Investigative AI Agent** | Agent loops, tool calling, state machines (raw Python first, then LangGraph), memory, MCP, guardrails, evals |
| **Sprint 8** | **Production ATLAS & Fine-Tuning** | FastAPI, Redis, background workers, Docker, observability, LoRA/QLoRA, reading research papers & reproducing experiments |

---

## Completed Sprints & Lessons
- [x] **Sprint 1 — ATLAS v0.1: Local Semantic Search CLI** (Completed! Semantic search over `docs/` using Gemini embeddings, JSON caching, and pure-Python cosine similarity. Notes: `notes/sprint-01-semantic-search.md`.)
- [~] Lesson 001 (Old Track): Python basics (`ex1`–`ex3` reviewed; f-string & `snake_case` habits already fixed in `test_embed.py`!).

## Topics Requiring Revision (Spaced Repetition Queue)
- f-strings: `{var}` not `${var}`
- `snake_case` naming convention (PEP 8)
- Always trace edge cases (e.g. `tokens < 1000`, `ERROR` vs `WARN` lengths)

## Projects Completed
- **ATLAS v0.1 — Local Semantic Search CLI** (`projects/atlas-v01/search.py`)

## Weak Areas
*(None blocking — continue checking edge-case guards like zero-norm vectors and mismatched vector lengths.)*

---

## Session Log
| Date | Session | Topics Covered | Outcome / Notes |
| --- | --- | --- | --- |
| 2026-12-26 | 001 | Workspace setup & Lesson 001 (old track) | Reviewed `ex1`–`ex3`. |
| 2026-12-27 | 002 | Sprint 1 COMPLETED — ATLAS v0.1 | Built working semantic search CLI (`search.py`) with `index.json` cache and pure-Python cosine similarity. All 3 test queries matched #1 by meaning (`0.6545`–`0.7255`). |
| 2026-12-28 | 003 | Sprint 2 IN PROGRESS — Step 1 done, Step 2 drafted | Set up `.venv` (Python 3.13). Completed `schemas.py` (`EntityType`, `Entity`, `Fact`, `ExtractedIntel`) with verified `ValidationError` guard. Drafted `extractor.py` (6 review items logged in `SPRINT_2_CONTINUE_PROMPT.txt`). |
