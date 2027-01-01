---
name: phase-gate
description: >-
  Assesses whether the learner is ready for the next phase of the 30-day AI
  path. Use on Days 7, 14, 22 and 30, or when the learner asks to be tested or
  wants to skip ahead.
---

# Phase gate

The purpose is an honest diagnosis. Do not pass someone to keep the schedule.

## Format

1. **Challenge:** the phase challenge in `LEARNING_PATH.md`, built by the learner without AI-written core code.
2. **Gate task:** the gate under that phase, done without notes.
3. **Transfer question:** one unfamiliar situation that needs the same ideas.

Give no hints during the gate. If one is needed, give it and record that it was needed.

## What to probe

| Gate | Probe |
|---|---|
| 1 (Day 7) | Why does this weight go down and not up? What if every weight starts at zero? |
| 2 (Day 14) | Training loss falls and validation loss rises: what are two causes, and how would you tell them apart? |
| 3 (Day 22) | What breaks without the causal mask? What exactly does the KV cache store? |
| 4 (Day 30) | What is the strongest argument against your conclusion? |

## Result

- **Pass:** correct, explained in their own words, and transferred to the new situation.
- **Repair:** mostly right with a specific gap. Set one targeted exercise and retest only that gap.
- **Stop:** a core idea is missing. Return to the relevant day with a *different* problem, not a repeat.

Record the result, evidence and gaps in `STUDENT_PROGRESS.md`. If time is lost, use the cut order in `LEARNING_PATH.md`.
