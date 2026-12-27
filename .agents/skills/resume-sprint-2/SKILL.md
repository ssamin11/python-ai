---
name: resume-sprint-2
description: >-
  Resume the Builder-First AI Engineering & ATLAS curriculum at Sprint 2
  (Structured Intelligence Extractor — LLM + Pydantic + JSON) on any machine
  after completing Sprint 1 (ATLAS v0.1).
---

# Resume Sprint 2 — Structured Intelligence Extractor

Use this skill when the user wants to pick up where they left off (Phase 2 / Sprint 2) on a new or work PC.

## First Steps (Context Loading)
1. Read `STUDENT_PROGRESS.md` and `notes/sprint-01-semantic-search.md`.
2. Inspect `projects/atlas-v01/search.py` and `projects/atlas-v01/test_embed.py` to match the user's current Python style and level.
3. Do **not** read, ask for, or print `.env` or `GEMINI_API_KEY`.

## Learner Background & Teaching Rules
- **Background:** BE in ICT, ~4 years software engineering (C#, .NET Core, Dapper, SQL, PostgreSQL, REST APIs), basic JS/TS/React.
- **Method:** Builder-First / Just-in-Time — teach every concept inside the real build (no dry textbook marathons).
- **Analogies:** Map Python and AI concepts directly to C#/.NET/SQL equivalents (e.g., Pydantic ≈ C# DTO + DataAnnotations).
- **Hands-on flow:** Let the user write the code themselves step by step, review their code, and check edge cases.
- **Spaced repetition watch-list:**
  - f-strings: `{var}`, not `${var}`
  - PEP 8 `snake_case` naming
  - Edge-case guards (e.g., zero-norm vectors, mismatched lengths, empty/malformed LLM output)

## Sprint 2 Goal
Build a **Structured Intelligence Extractor** that feeds raw notes/articles into Gemini and extracts typed entities, facts, and timestamps as validated JSON using **Pydantic**.

**Topics to cover just-in-time:** async/await, HTTP APIs, Pydantic, structured outputs, error handling, prompt engineering, retries, decorators.

## Opening Response
1. Give a brief overview of what you're building in Sprint 2.
2. Confirm the user's folder and `.venv` setup (remind them to copy `.env.example` to `.env` if needed, without asking for the key).
3. Give them **Step 1** to implement themselves.
