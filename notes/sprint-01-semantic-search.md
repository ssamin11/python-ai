# Sprint 1 Notes — ATLAS v0.1: Local Semantic Search Engine

## What We Built
A working semantic search CLI ([search.py](file:///d:/Python%20AI/projects/atlas-v01/search.py)) that:
1. Reads `.md` documents from `docs/` using `pathlib.Path`.
2. Converts each document into a 768-dimensional embedding vector using `google-genai` (`gemini-embedding-001`, `task_type="RETRIEVAL_DOCUMENT"`).
3. Caches embeddings in `index.json` via `json.loads` / `json.dumps` so subsequent queries skip re-embedding.
4. Embeds user queries with `task_type="RETRIEVAL_QUERY"`.
5. Ranks documents using pure-Python **cosine similarity** (dot product / product of vector norms).

## Key Python Concepts Learned Inside the Build
- **Virtual environments & secrets:** `python -m venv .venv`, `pip install`, `.env` + `python-dotenv`, `.gitignore`.
- **Lists, dicts & fixed schemas:** Keeping consistent dict keys (`"filename"`, `"text"`, `"embedding"`) just like a C# DTO / DB row.
- **Files & JSON:** `Path.glob("*.md")`, `read_text()`, `write_text()`, `json.loads()`, `json.dumps(..., indent=2)`.
- **Modules & `if __name__ == "__main__":`:** Importing a `.py` file executes its top-level code unless guarded.
- **Generator expressions, `zip`, tuples & sorting:** `sum(a * b for a, b in zip(vec_a, vec_b))`, `sorted(results, reverse=True)`, tuple unpacking in `for`.

## Key AI / Math Concepts Learned Inside the Build
- **Embeddings:** High-dimensional float vectors representing *meaning* (not reversible encryption of characters).
- **Task types:** `RETRIEVAL_DOCUMENT` vs `RETRIEVAL_QUERY` tunes embeddings for asymmetric search.
- **Cosine similarity:** Measures the *angle* (direction) between two vectors, ignoring magnitude so short queries match long documents fairly.

## Proof It Worked (Live Results)
- `"how do I avoid thundering herd when redis keys expire"` → `0.7255 caching_patterns.md` (matched "cache stampede" semantically!)
- `"why should founders talk to customers before coding"` → `0.7005 startup_notes.md`
- `"speed up slow sql where clause on huge table"` → `0.6545 postgres_indexing.md`
