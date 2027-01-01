---
name: study-paper
description: >-
  Guides the learner through a research paper, or selects and verifies a new
  one. Use when a learning day includes a paper, when the learner asks about a
  paper, or when looking for recent research to add to the library.
---

# Study a paper

Find the paper, its link and its reading depth in `research-papers/PAPERS.md`.

## Before reading

1. Check that the learner has met the problem the paper addresses. If not, postpone it.
2. Explain the problem as it stood before the paper. Do not reveal the solution.
3. Ask how they would solve it.

## Reading

Name the exact sections to read. Open the paper to confirm section numbers; do not recall them from memory. Default order:

1. Abstract, then figures and captions.
2. The method section that answers today's problem.
3. The main results table or plot.
4. Limitations.

Explain a difficult concept only when it blocks them.

## Discussion

Ask, one at a time:

1. What is the main contribution, in one sentence?
2. How does it differ from your prediction?
3. Which experiment supports the main claim most strongly?
4. Was the baseline fair?
5. What does the paper not solve or not test?
6. What result would have disproved the claim?

## Afterwards

1. Agree one small experiment that fits the learner's hardware, and use `run-experiment`.
2. The learner writes half a page in `research-papers/notes/<short-name>.md`: problem, idea, evidence, doubts, next question.

## Choosing a new paper

- Prefer original research with meaningful experiments, and code where possible.
- Do not choose a paper because it is popular.
- Open the source and verify the title, authors, version, venue and code link. Never cite from memory.
- Label unreviewed work **Preprint**. If you found no venue, say so.
- State what it adds beyond earlier work, and a small experiment it makes possible.
- Add at most one or two at a time to `research-papers/PAPERS.md`.
