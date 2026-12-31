# Projects & Experiments

Two parallel tracks (see [STUDENT_PROGRESS.md](../STUDENT_PROGRESS.md) and [ttt-and-modern-llm-syllabus.md](../research-papers/ttt-and-modern-llm-syllabus.md)):

## Engineering Track (`projects/`)
- `lesson-001/` — Initial Python warmup exercises (archived)
- `atlas-v01/` — Sprint 1 (completed: `search.py`) & Sprint 2 (in progress: `schemas.py`, `extractor.py`)
- Future `atlas-v02` … `atlas-v05` evolve only when driven by real engineering needs (evals, provider abstraction, persistent temporal memory).

## Research Track (`experiments/` — created starting Sprint 3)
Independent, small, reproducible experiments kept decoupled from ATLAS:
- `exp-a-icl-probe/` — In-context learning behavior & failure modes (Sprint 3)
- `exp-b-micro-backprop/` — Weights, loss & backprop from scratch vs. PyTorch (Sprint 4)
- `exp-c-micro-transformer/` — Tiny Transformer & open-weight activation inspection (Sprint 5)
- `exp-d-lora-anatomy/` — Full fine-tuning vs. LoRA rank & collateral drift (Sprint 6)
- `exp-e-reward-hacking/` — Policy gradient, reward models & deliberate reward hacking (Sprint 7)
- `exp-f-forgetting/` — Continual learning & catastrophic forgetting (Sprint 8)
- `exp-g-tiny-ttt/` — Tiny TTT vs. frozen, ICL, RAG & recurrent baselines (Sprint 9)
- `exp-h-original/` — Paper reproduction & original hypothesis investigation (Sprint 10)
