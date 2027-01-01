# Student Progress: AI Engineering & Research

## Profile
- **Background:** BE in ICT, ~4 years software engineering (C#, .NET Core, Dapper, SQL, PostgreSQL, REST APIs). Basic Python, JS/TS/React.
- **Method:** problem → prediction and design → just-in-time concept → independent implementation → review → controlled experiment → reflection.
- **Goal:** independently understand, build and investigate AI systems. Research direction is deliberately undecided until Day 26.

## Current status
- **Plan:** [30-day learning path](LEARNING_PATH.md), written down 2027-01-01.
- **Sprint 1:** completed. ATLAS v0.1 semantic search (`projects/atlas-v01/search.py`).
- **Sprint 2:** completed. Structured Intelligence Extractor ([notes](notes/sprint-02-structured-extraction.md)).
- **Next:** Day 1 (`LEARNING_PATH.md`).

### Sprint 2 open items
- [x] `extractor.py` checks whether the output file exists *before* calling Gemini
- [x] The cached result is validated with `ExtractedIntel.model_validate_json(...)` and printed on both paths
- [x] Remove the redundant `else:` after each `raise`
- [x] Step 3: batch extraction over `docs/`, with one output per source file in `outputs/`
- [x] Step 3: retries for temporary API failures (`429, 500, 503, 504` with exponential backoff), and per-file `try/except` with summary
- [ ] Optional: async version
- [x] Write short notes in `notes/sprint-02-structured-extraction.md` in your own words
- Moved to Day 19: Ollama integration

### Decisions to confirm
Defaults are in use until the learner says otherwise.
- [ ] Pace: 30 study days over about five weeks
- [ ] Failed gates stop progress until repaired
- [ ] ATLAS only on Day 0 and Day 25
- [ ] Colab available from Day 18

## Phase gates

| Gate | Task | Result | Evidence / gaps |
|---|---|---|---|
| 1 (Day 7) | Derive every weight update in a 2-2-1 network | Not attempted | |
| 2 (Day 14) | Diagnose a failing run from curves and gradients | Not attempted | |
| 3 (Day 22) | Trace a prompt to a sampled token, with shapes | Not attempted | |
| 4 (Day 30) | Defend an original experiment | Not attempted | |

## Genuinely understood
Add an entry only when the learner has explained it or shown it working.

| Date | Concept | Evidence |
|---|---|---|
| 2026-12-27 | Embedding search with cosine similarity | Built `search.py` in pure Python; 3 of 3 test queries ranked the right document first |
| 2026-12-28 | Pydantic validation | `schemas.py` rejects `confidence=1.5` with a handled `ValidationError` |
| 2027-01-01 | Exponential-backoff retry policy (transient vs permanent errors) | Correctly traced `429 → 429 → success` = `3s` sleep (`1s + 2s`) and `401` = `1` API call, `0s` sleep |
| 2027-01-01 | Cache-first batch extraction with per-file error isolation | Fixed `extractor.py` to validate cache before calling Gemini; generated 4 JSON files in `outputs/`; added per-file `try/except` and summary |

## Revision queue
- f-strings: `{var}` not `${var}`
- `snake_case` naming (PEP 8)
- Edge cases: blank text, empty responses, zero-norm vectors, mismatched vector lengths
- `intel.model_dump_json(indent=2)` instead of `json.dumps` on a Pydantic `BaseModel`
- Check the cache *before* making an external API call

## Weak areas
- NumPy and array shapes: not yet assessed
- ML mathematics: not yet assessed

## Research question log
Add one question per session. Day 26 starts from this list.

| Date | Question | What prompted it |
|---|---|---|

## Completed work
- [x] Sprint 1: ATLAS v0.1 ([notes](notes/sprint-01-semantic-search.md))
- [x] Sprint 2: Structured Intelligence Extractor ([notes](notes/sprint-02-structured-extraction.md))
- [~] Lesson 001 (old track): Python basics, `ex1`–`ex3` reviewed

## Session log
| Date | Session | Topics Covered | Outcome / Notes |
| --- | --- | --- | --- |
| 2026-12-26 | 001 | Workspace setup & Lesson 001 (old track) | Reviewed `ex1`–`ex3`. |
| 2026-12-27 | 002 | Sprint 1 COMPLETED — ATLAS v0.1 | Built working semantic search CLI (`search.py`) with `index.json` cache and pure-Python cosine similarity. All 3 test queries matched #1 by meaning (`0.6545`–`0.7255`). |
| 2026-12-28 | 003 | Sprint 2 IN PROGRESS — Step 1 done, Step 2 drafted | Set up `.venv` (Python 3.13). Completed `schemas.py` (`EntityType`, `Entity`, `Fact`, `ExtractedIntel`) with verified `ValidationError` guard. Drafted `extractor.py` (6 review items logged in `SPRINT_2_CONTINUE_PROMPT.txt`). |
| 2026-12-31 | 004 | Curriculum Redesign Approved (Sprint 3–10) | Replaced linear ATLAS-only plan with Dual-Track Independent Builder & Research syllabus (`research-papers/ttt-and-modern-llm-syllabus.md`). Preserved Sprint 1 & Sprint 2. |
| 2027-01-01 | 005 | 30-day path replaces Sprint 3–10 | Added `LEARNING_PATH.md`, `AGENTS.md`, the paper library and agent skills. No new learning content covered. |
| 2027-01-01 | 006 | Sprint 2 code complete (Day 0) | Fixed cache order, Pydantic cache validation, batch extraction over `docs/*.md` into `outputs/`, per-file `try/except` summary, and `range(3)` exponential-backoff retries on transient `APIError` codes. Verified retry trace (`3s` for two `429`s; `1` call/`0s` for `401`). Only `notes/sprint-02-structured-extraction.md` left. |
