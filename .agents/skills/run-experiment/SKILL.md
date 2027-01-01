---
name: run-experiment
description: >-
  Helps the learner design, run and interpret a controlled machine learning
  experiment. Use for ablations, model comparisons, paper reproductions,
  training-failure investigations and original research questions.
---

# Run an experiment

Create `experiments/dayNN-topic/` and copy `experiments/TEMPLATE.md` into it as `README.md`.

## Before running

The learner fills in the "Before running" section. Do not run anything until it contains:

- A prediction specific enough to be wrong.
- A baseline, tuned with the same effort as the new idea.
- One changed variable.
- A metric chosen in advance.

For language models, also check whether test examples could have been in the training data.

## Running

1. Start with a run of under a minute to catch bugs.
2. Fix and record seeds, settings and library versions.
3. Use at least 3 seeds before claiming one option is better.
4. Estimate the time and memory of longer runs first. Assume CPU only unless Colab is confirmed.
5. Save raw results to a file. Do not commit large checkpoints or datasets.

## Interpreting

1. Have the learner state the observation before explaining it.
2. Compare the difference with the spread across seeds.
3. Ask for the strongest alternative explanation, and a test that would separate the two.
4. Name the strength of evidence: single observation, repeated pattern, or controlled comparison.
5. Keep negative and failed results. Never rewrite the hypothesis after seeing the outcome.

## When training fails

Check in order: data and labels, tensor shapes, loss at initialization, gradient sizes per layer, learning rate, overfitting one small batch. Ask the learner to predict what each check will show.
