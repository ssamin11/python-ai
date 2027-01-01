# 30-Day Learning Path

**Goal:** become someone who can independently understand, build and investigate AI systems.

**Created:** 2027-01-01. Replaces the earlier [Sprint 3–10 syllabus](research-papers/ttt-and-modern-llm-syllabus.md).
**Current position:** see [STUDENT_PROGRESS.md](STUDENT_PROGRESS.md).
**Papers and links:** see [research-papers/PAPERS.md](research-papers/PAPERS.md).

## Working assumptions

These are recommended defaults. The learner has not explicitly confirmed them yet.

| Decision | Default |
|---|---|
| Pace | 30 *study* days, one rest day a week, about five calendar weeks |
| Failed gate | Stop and repair, even if the schedule slips |
| ATLAS | Day 0 and Day 25 only during the foundation |
| Compute | CPU to Day 17, Colab from Day 18 |

## Overview

| Phase | Days | Question | Main tools |
|---|---|---|---|
| Day 0 | before Day 1 | Close Sprint 2 | Pydantic, Gemini |
| 1 / Sprint 3 | 1–7 | How does a machine learn? | Pure Python, NumPy |
| 2 / Sprint 4 | 8–14 | Why is deep learning hard? | PyTorch |
| 3 / Sprint 5 | 15–22 | What is inside an LLM? | PyTorch, Ollama, Hugging Face, TransformerLens |
| 4 / Sprint 6 | 23–30 | Can I investigate on my own? | PEFT, evaluation tools |

## Day 0: close Sprint 2

One session, outside the 30 days.

- Fix caching in [extractor.py](projects/atlas-v01/extractor.py): it calls Gemini before checking the cache.
- Add retries and batch extraction. Async is optional.
- Ollama integration moves to Day 19.

## Phase 1 / Sprint 3: How does a machine learn?

| Day | Problem | Concepts | Math | Paper |
|---|---|---|---|---|
| 1 | Find the rule behind data by guessing weights | Features, labels, loss, regression, train/test; supervised, unsupervised, reinforcement learning | Dot product, lines | |
| 2 | Build a perceptron, then give it XOR | Weights, bias, linear separability, classification; biological vs artificial neurons | Planes | Rosenblatt |
| 3 | Improve one weight without guessing | Gradient descent, learning rate | Derivatives | |
| 4 | Solve XOR with hand-picked weights | Hidden layers, sigmoid/tanh/ReLU, forward propagation | Function composition | |
| 5 | Work out which weight caused an error | Backpropagation by hand, numerical gradient checking | Partial derivatives, chain rule | Rumelhart et al. |
| 6 | Train XOR and log every weight at every step | Training loop, failed seeds, softmax, cross-entropy | Exponentials, logs, probability | |
| 7 | **Challenge:** NumPy digit classifier, no autograd | Everything so far, plus accuracy, precision, recall, confusion matrix | Matrix multiplication | |

**Gate 1:** on paper, derive and explain every weight update in a 2-2-1 network.

## Phase 2 / Sprint 4: Why is deep learning hard?

| Day | Problem | Concepts | Math | Paper |
|---|---|---|---|---|
| 8 | Build a tiny autograd engine and match PyTorch's gradients | Computation graphs, tensors, batching | Shapes, broadcasting | |
| 9 | Race SGD, momentum and your own Adam | Optimizers, learning-rate sensitivity | Moving averages | Adam |
| 10 | Rescue a 20-layer network that will not train | Initialization, vanishing/exploding gradients, normalization, residuals | Variance | ResNet |
| 11 | Make a network memorize random labels | Overfitting, underfitting, generalization, dropout, weight decay | Mean, spread across seeds | Rethinking Generalization |
| 12 | Shift images a few pixels and watch an MLP fail | CNNs, built-in assumptions | Convolution | LeCun et al., AlexNet |
| 13 | Recall a symbol seen 50 steps ago | RNN, LSTM, GRU | Repeated multiplication | |
| 14 | **Challenge:** diagnose sabotaged training scripts, then beat a baseline with one controlled change over 3+ seeds | Debugging, fair comparison | Comparing noisy results | |

**Gate 2:** diagnose a failing run from its loss curves and gradients alone.

## Phase 3 / Sprint 5: What is inside an LLM?

| Day | Problem | Concepts | Math | Paper |
|---|---|---|---|---|
| 15 | Predict the next character | Embeddings, representation learning, language modeling | Entropy, perplexity | |
| 16 | Solve Day 13's recall task without recurrence | Query, Key, Value, self-attention | Scaled dot products | |
| 17 | Turn attention into a Transformer block | Multi-head attention, causal mask, position, residuals, normalization, feed-forward layers | Tensor reshaping | Attention Is All You Need |
| 18 | Train a tiny GPT, then remove parts | Pretraining, next-token prediction, ablations | | |
| 19 | Explain why generation is slow, then speed it up | Tokenization, logits, sampling, KV cache, context windows; Ollama | Temperature | |
| 20 | Look inside GPT-2 small | Activations, attention patterns; encoder-only, decoder-only, encoder-decoder | | BERT |
| 21 | Teach a model a task without changing its weights | In-context learning, flipped-label tests | | GPT-3, Induction Heads |
| 22 | **Challenge:** predict, then test, how one internal change affects behavior | Everything so far | | |

**Gate 3:** trace a prompt from text to sampled token, giving the tensor shape at each step.

## Phase 4 / Sprint 6: Become an experimenter

| Day | Work | Concepts | Math | Paper |
|---|---|---|---|---|
| 23 | Fine-tune a small open model with LoRA | SFT, PEFT | Matrix rank | LoRA |
| 24 | Did it improve, and what did it forget? | Evaluation, catastrophic forgetting, preference optimization, RLHF, reasoning-oriented training | Expectation | InstructGPT, DPO (optional) |
| 25 | **ATLAS:** compare prompting, RAG with citations, and the base model | External memory, hallucination, error analysis | Confidence intervals | RAG |
| 26 | Survey four research tracks and choose one | Finding a testable question | | One or two per track |
| 27 | Reproduce one small result from that track | Claims vs evidence | | Chosen paper |
| 28–29 | Run an original experiment | Hypothesis, baseline, seeds | Confidence intervals | |
| 30 | Write up, defend, plan the next 60 days | Research judgment | | |

**Gate 4:** defend the experiment against the strongest alternative explanation.

### Research tracks on Day 26

The learner chooses. Do not choose for them.

- **Reasoning:** when is extra inference-time computation worth its cost?
- **Adaptation:** how does changing activations differ from updating parameters?
- **Interpretability:** can we find meaningful features inside a model?
- **Agents:** what separates a good demo from a reliable system?

Other directions are welcome: continual learning, memory, multimodal models, efficiency, compression.

## If the schedule slips

Cut in this order: GRU, AlexNet, BERT, ATLAS citations, the Day 27 reproduction.

**Never cut** Days 3–6, 16–18 or 28–29.

## Realistic outcome

- **Alone:** build and debug small networks, explain a Transformer in detail, fine-tune a small model, run a controlled experiment.
- **With effort:** read most empirical papers and reproduce a scaled-down claim.
- **Not yet:** follow theory-heavy proofs, train at scale, or reliably judge novelty.

## Known gaps

1. NumPy fluency, especially array shapes, needs extra practice in Phases 1 and 2.
2. Statistics starts on Day 11 and needs continued study.
3. Data collection, cleaning and contamination get little time.
4. Reinforcement learning is covered for intuition only.
5. Distributed training and GPU profiling are left out.
