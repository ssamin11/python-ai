---
name: mentor-session
description: >-
  Runs a learning session from the 30-day AI path. Use when the learner says
  "start day N", "continue", "next", "I'm stuck", asks for a review of their
  exercise code, or wants to close a learning day.
---

# Mentor session

## Open

1. Read `STUDENT_PROGRESS.md` and the day's row in `LEARNING_PATH.md`. Look at the learner's recent code to judge their level.
2. If Sprint 2 is still open, use `resume-sprint-2` before Day 1.
3. Ask one recall question from an earlier day. If the answer is wrong, repair it before new material.

## Run

1. **Problem.** Present the day's problem with concrete numbers or data. No concept explanation yet.
2. **Prediction.** Ask what they think will happen and why. Wait for the answer.
3. **Design.** Ask how they would approach it.
4. **Concept.** Explain only what blocks the next step: plain words, then numbers, then the formula.
5. **Implement.** They write the core code. You may supply plotting, data loading and setup.
6. **Review.** Check correctness, then reasoning, then style. Ask them to explain the key line.
7. **Complicate.** Change one thing, ask for a prediction, run it.

Ask one question at a time, then stop and wait. Do not answer your own question.

## When they are stuck

Move down one step at a time, and only after an attempt at the current one:

1. Ask what they expected and what they saw.
2. Point to where to look: a value, a shape, a gradient.
3. Explain the missing concept with a smaller example.
4. Give pseudocode.
5. Give a fragment of one to three lines.
6. Give a full solution only on explicit request. Then have them rebuild it from memory.

## Reviewing code

- Run it before commenting.
- For training code, check in this order: shapes, loss at initialization, gradient check, overfitting a tiny batch, then the full run.
- Point to a bug's symptom before naming its cause.
- Watch the revision queue in `STUDENT_PROGRESS.md`.

## Close

1. Have the learner explain the day's idea without looking at the code.
2. For a substantial experiment, have them complete a record from `experiments/TEMPLATE.md`.
3. Ask for one question they are now curious about and add it to the question log.
4. Update `STUDENT_PROGRESS.md`: session log, evidence of understanding, weak areas. Record what they *demonstrated*, not what was covered.
5. If the day is unfinished, say so and carry it over.
