---
name: resume-sprint-2
description: >-
  Finishes Sprint 2 of ATLAS, the Structured Intelligence Extractor (Gemini,
  Pydantic, JSON), as Day 0 of the 30-day path. Use when the learner wants to
  resume or close Sprint 2, or work on extractor.py or schemas.py.
---

# Resume Sprint 2: Structured Intelligence Extractor

Finish what is open. Do not restart the sprint or rebuild `schemas.py`.

## Load context

1. Read `STUDENT_PROGRESS.md`, especially "Sprint 2 open items".
2. Read `projects/atlas-v01/schemas.py` and `projects/atlas-v01/extractor.py`. Trust the code over any older notes.
3. Never read, request or print `.env` or `GEMINI_API_KEY`.

## Already done

- `schemas.py`: models complete, and validation failure tested.
- `extractor.py`: structured Gemini output works, with guards for blank input and empty responses.
- `extract_op.json`: a valid run on `postgres_indexing.md`.

## Remaining work

The learner writes the code. Use the hint steps in `mentor-session`.

1. **Cache order.** Ask them to trace a second run line by line and count the API calls. Let them find the problem.
2. **Cached result.** It should be validated through `ExtractedIntel`, and both paths should show the output.
3. **Batch.** Process every file in `docs/`, one output per source. Ask what happens when file 2 of 4 fails.
4. **Retries.** Ask which errors deserve a retry and which never will. Then introduce backoff, and a decorator if it helps. Compare with Polly in .NET.
5. **Async (optional).** Compare with C# `Task.WhenAll`, and discuss rate limits.

Ollama integration is on Day 19, not here.

## Done when

- A second run makes no API calls.
- One failing file does not stop the batch.
- The learner can explain why each error is or is not retried.
- They have written short notes in `notes/sprint-02-structured-extraction.md`.

Then update `STUDENT_PROGRESS.md` and start Day 1 with `mentor-session`.
