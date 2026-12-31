# Student Progress — AI Engineering & Research (Independent Builder Track)

## Profile Summary
- **Background:** BE in ICT, ~4 years software engineering (C#, .NET Core, Dapper, SQL, PostgreSQL, REST APIs). Basic Python, JS/TS/React.
- **Learning Strategy:** **Problem-First / Independent Builder & Research Track** — no tutorial hell, no passive marathons. Problem → design & prediction → just-in-time concept → docs/paper excerpt → independent implementation → review & critique → controlled ablation → reflection.
- **End Goal:** Independent AI engineer & researcher capable of identifying an interesting AI problem, understanding the science behind it, designing controlled experiments, and building solutions — progressing toward adaptive AI, continual learning, and TTT without assuming any single direction is the only answer.

---

## Current Status
- **Sprint 1:** **COMPLETED** — ATLAS v0.1 Local Semantic Search CLI (`projects/atlas-v01/search.py`).
- **Sprint 2:** **IN PROGRESS** — Structured Intelligence Extractor (`schemas.py` complete with `ValidationError` test; `extractor.py` drafted and `extract_op.json` holds a valid run on `postgres_indexing.md`; open review items + Step 3 batch/retry/async tracked in [SPRINT_2_CONTINUE_PROMPT.txt](SPRINT_2_CONTINUE_PROMPT.txt)).
- **Next:** Close out Sprint 2 (fix remaining `extractor.py` review items + Step 3), then launch **Sprint 3**.

---

## Dual-Track Curriculum (Full Details: [ttt-and-modern-llm-syllabus.md](research-papers/ttt-and-modern-llm-syllabus.md))

| Sprint | Engineering Track (ATLAS) | Research Track (Experiments / Lab) | Primary Milestone |
| --- | --- | --- | --- |
| **Sprint 1** *(Done)* | ATLAS v0.1 — Local Semantic Search CLI | *(Embeddings & cosine similarity foundations)* | M1 (start) |
| **Sprint 2** *(In Progress)* | Structured Intelligence Extractor (LLM + Pydantic + JSON) | *(Structured generation & schema reliability)* | M1 |
| **Sprint 3** | ATLAS v0.2 — Grounded Retrieval + Eval Harness | **Exp A:** In-Context Learning Probe | **M1** |
| **Sprint 4** | Reproducible Experiment Runner & JSONL Logger | **Exp B:** Weights, Loss & Backprop From Scratch (+ PyTorch) | M2 (start) |
| **Sprint 5** | ATLAS v0.3 — Open-Weight Provider Layer (Ollama / HF) | **Exp C:** Micro-Transformer & Activation Inspection | **M2** → M3 (start) |
| **Sprint 6** | ATLAS v0.4 — Eval-Driven Fix (Prompt vs RAG vs LoRA) | **Exp D:** Full Fine-Tune vs LoRA Rank & Collateral Drift | **M3** → M4 (start) |
| **Sprint 7** | Adversarial Testing of ATLAS Evaluators | **Exp E:** RL, Reward Models & Deliberate Reward Hacking | **M4** |
| **Sprint 8** | ATLAS v0.5 — Persistent & Temporal Memory (`pgvector` + SQL) | **Exp F:** Continual Learning & Catastrophic Forgetting | M5 (part 1) |
| **Sprint 9** | Technical Memo — Does ATLAS Actually Need TTT? | **Exp G:** Tiny TTT vs Frozen, ICL, RAG & Recurrent Baselines | **M5** → M6 (start) |
| **Sprint 10** | Optional ATLAS Research Workbench Packaging | Paper Reproduction, Critique & Original Hypothesis Investigation | **M6 & M7** |

---

## Long-Term Milestones
- [ ] **M1:** Independently build useful, evaluated AI applications (S1–S3)
- [ ] **M2:** Understand how neural nets, gradients, and Transformers actually work (S4–S5)
- [ ] **M3:** Inspect activations and run/modify open-weight models (S5–S6)
- [ ] **M4:** Implement SFT, LoRA, RL, and reward-hacking experiments (S6–S7)
- [ ] **M5:** Test continual learning, forgetting, and TTT against strong baselines (S8–S9)
- [ ] **M6:** Reproduce published research claims and spot hidden assumptions (S9–S10)
- [ ] **M7:** Formulate and test original research hypotheses rigorously (S10+)

---

## Completed Sprints & Lessons
- [x] **Sprint 1 — ATLAS v0.1: Local Semantic Search CLI** (`projects/atlas-v01/search.py`; notes: `notes/sprint-01-semantic-search.md`).
- [~] **Sprint 2 — Structured Intelligence Extractor** (`schemas.py` verified; `extractor.py` drafted with valid `extract_op.json`; remaining review items + Step 3 pending).
- [~] Lesson 001 (Old Track): Python basics (`ex1`–`ex3` reviewed).

## Topics Requiring Revision (Spaced Repetition Queue)
- f-strings: `{var}` not `${var}`
- `snake_case` naming convention (PEP 8)
- Always trace edge cases (e.g. `if not text.strip():`, `if not response.text:`, zero-norm vectors, mismatched vector lengths)
- `intel.model_dump_json(indent=2)` instead of `json.dumps` on Pydantic `BaseModel`
- Check cache existence *before* making external API calls

## Projects & Experiments Completed
- **ATLAS v0.1 — Local Semantic Search CLI** (`projects/atlas-v01/search.py`)

## Weak Areas
*(None blocking — keep checking edge-case guards, cache-before-call ordering, and explaining mechanisms in your own words.)*

---

## Session Log
| Date | Session | Topics Covered | Outcome / Notes |
| --- | --- | --- | --- |
| 2026-12-26 | 001 | Workspace setup & Lesson 001 (old track) | Reviewed `ex1`–`ex3`. |
| 2026-12-27 | 002 | Sprint 1 COMPLETED — ATLAS v0.1 | Built working semantic search CLI (`search.py`) with `index.json` cache and pure-Python cosine similarity. All 3 test queries matched #1 by meaning (`0.6545`–`0.7255`). |
| 2026-12-28 | 003 | Sprint 2 IN PROGRESS — Step 1 done, Step 2 drafted | Set up `.venv` (Python 3.13). Completed `schemas.py` (`EntityType`, `Entity`, `Fact`, `ExtractedIntel`) with verified `ValidationError` guard. Drafted `extractor.py` (6 review items logged in `SPRINT_2_CONTINUE_PROMPT.txt`). |
| 2026-12-31 | 004 | Curriculum Redesign Approved (Sprint 3–10) | Replaced linear ATLAS-only plan with Dual-Track Independent Builder & Research syllabus (`research-papers/ttt-and-modern-llm-syllabus.md`). Preserved Sprint 1 & Sprint 2. |
