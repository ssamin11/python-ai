# AI Engineering & Research Journey — Independent Builder Track (Sprint 3–10)

> **Status: SUPERSEDED on 2027-01-01** by [LEARNING_PATH.md](../LEARNING_PATH.md). Kept for reference only; agents should not follow this plan.
> Originally approved 2026-12-31.

---

## 1. Roadmap Architecture: Two Parallel Tracks

```mermaid
flowchart TD
    S1["Sprint 1 (Done): ATLAS v0.1 Semantic Search"] --> S2["Sprint 2 (In Progress): Structured Extractor"]
    S2 --> S3E["S3 Eng: ATLAS v0.2 Grounded Retrieval + Eval Harness"]
    S2 --> S3R["S3 Res: Exp A — In-Context Learning Probe"]

    S3E --> S4E["S4 Eng: Reproducible Experiment Runner & Logger"]
    S3R --> S4R["S4 Res: Exp B — Weights, Loss & Backprop From Scratch"]

    S4E --> S5E["S5 Eng: ATLAS v0.3 Open-Weight Provider Layer"]
    S4R --> S5R["S5 Res: Exp C — Micro-Transformer & Activation Inspection"]

    S5E --> S6E["S6 Eng: ATLAS v0.4 Eval-Driven Fix (Prompt vs RAG vs LoRA)"]
    S5R --> S6R["S6 Res: Exp D — Full Fine-Tune vs LoRA Rank & Drift"]

    S6E --> S7E["S7 Eng: Adversarial Testing of ATLAS Evaluators"]
    S6R --> S7R["S7 Res: Exp E — RL, Reward Models & Reward Hacking"]

    S7E --> S8E["S8 Eng: ATLAS v0.5 Persistent & Temporal Memory (Postgres)"]
    S7R --> S8R["S8 Res: Exp F — Continual Learning & Catastrophic Forgetting"]

    S8E --> S9E["S9 Eng: Design Memo — Does ATLAS Need TTT?"]
    S8R --> S9R["S9 Res: Exp G — Tiny TTT vs ICL, RAG & Recurrent Baselines"]

    S9E --> S10["S10 Capstone: Paper Reproduction & Original Hypothesis"]
    S9R --> S10
```

### Operating Rules Across Every Sprint
- **Engineering Track (`projects/atlas-*`):** Ship useful software where engineering decisions (interfaces, evals, caching, persistence) are driven by concrete failures — never by forcing research toy code into production.
- **Research Track (`experiments/exp-*`):** Small, isolated, fast-iterating Python/PyTorch scripts built to test falsifiable hypotheses about how models represent, learn, and adapt.
- **Every major problem follows the loop:** Problem first → your design & prediction → just-in-time concept → docs/paper excerpt → your implementation → code/reasoning review & critique → controlled ablation → reflection & next hypothesis.
- **No fixed schedules:** Progress by verified understanding and completed experiments, not calendar weeks.
- **Honest progress signal:** Completing a sprint means *explaining the mechanism in your own words and surviving critical review*, not just getting a script to exit with code `0`.

---

## 2. Milestone Map

| Milestone | Target | Achieved In | Honest Boundary (What This Does *Not* Guarantee) |
| --- | --- | --- | --- |
| **M1** | Independently build useful, evaluated AI applications | S1–S3 | Not full-scale distributed MLOps/cloud deployment |
| **M2** | Understand how neural nets, gradients, and Transformers actually work | S4–S5 | Not deriving every frontier architecture proof from scratch |
| **M3** | Inspect activations and run/modify open-weight models | S5–S6 | Local experiments use small models (tens–hundreds of M to ~3B params) |
| **M4** | Implement SFT, LoRA, RL, and reward-hacking experiments | S6–S7 | Not running full-scale post-training clusters |
| **M5** | Test continual learning, forgetting, and TTT against strong baselines | S8–S9 | Toy/small-scale evidence reveals mechanisms, not frontier scaling laws |
| **M6** | Reproduce published research claims and spot hidden assumptions | S9–S10 | Focuses on one verifiable mechanism/plot per paper, not full benchmarks |
| **M7** | Formulate and test original research hypotheses rigorously | S10+ | Builds the *skill* to investigate originality; does not promise a breakthrough |

---

## 3. The Adaptation Design Space (Why TTT Is Not Treated as the Only Path)

Across Sprints 3–10, empirically compare **six distinct adaptation mechanisms** along the same axes (update cost, persistence, forgetting risk, inspectability, latency):

| Mechanism | Where State Lives | Weight Changes? | Primary Failure Mode | Explored In |
| --- | --- | --- | --- | --- |
| **External Memory / RAG** | Database / index outside model | No | Retrieval miss, stale/contradictory docs | S3, S8 |
| **In-Context Learning (ICL)** | Activations / KV cache | No | Context limits, order sensitivity, brittle priors | S3, S5 |
| **Recurrent / Hidden State** | Compressed latent vector | No | Bottlenecked capacity, long-horizon decay | S9 |
| **Activation Steering** | Residual stream intervention | No | Fragile generalization, side effects | S5, S10 |
| **SFT / LoRA / Modular Adapters** | Low-rank weight deltas | Yes (offline) | Catastrophic forgetting, distribution drift | S6, S8 |
| **TTT / Fast Weights / Online Updates** | Per-sequence / live weights | Yes (online) | Self-supervised proxy mismatch, compute overhead, instability | S9, S10 |

---

## 4. Just-in-Time Tooling Schedule

No tool is introduced before a concrete problem demands it.

| Tool / Framework | Introduced In | Why *Now* (Not Earlier) |
| --- | --- | --- |
| Custom JSONL/CSV logger + deterministic eval script | S3–S4 | Learn what experiment tracking *tracks* before adopting a platform |
| **PyTorch** | S4 | Only after manual NumPy/Python gradients become tedious |
| **Ollama** & **Hugging Face Transformers** | S5 | Needed to inspect and compare real open-weight models locally |
| **TransformerLens** (after raw PyTorch hooks) | S5 | Speeds up activation patching/inspection once you know what a hook is |
| **PEFT / LoRA** + **CUDA/VRAM basics** | S6 | Needed when full fine-tuning runs out of memory/compute |
| **TRL** (after raw PyTorch policy loop) | S7 | Compare your manual RL/reward loop against library abstractions |
| Eval framework (e.g., `lm-eval-harness` or custom task suites) | S6–S7 | Measure collateral capability drift beyond your target task |
| **PostgreSQL + `pgvector`** | S8 | Reuses your existing SQL strength when ATLAS needs durable temporal memory |
| W&B / MLflow *(optional)* | S8–S10 | Only if cross-run comparison outgrows your local logger |

---

## 5. Sprint-by-Sprint Plan (Sprints 3–10)

### Sprint 3 — External Memory vs. In-Context Adaptation
*Connects directly to Sprint 2. Primary Milestone: M1.*

- **Problem to Investigate:** Your Sprint 1 CLI returns the closest *whole file*, not a grounded answer — and a frozen LLM can sometimes learn a brand-new rule from prompt examples without any weight update. How do *external retrieval* and *in-context adaptation* actually work, and where does each silently fail?
- **Artifacts / Experiments:**
  - *Eng Track (ATLAS v0.2):* Grounded Q&A engine over your `docs/` (and a slightly larger real note set) that cites exact passages and refuses to answer when evidence is missing.
  - *Res Track (Exp A — In-Context Learning Probe):* A script testing whether a frozen LLM learns a synthetic rule (e.g., novel operator, remapped classification labels, or fact that contradicts pretraining) purely from few-shot examples.
- **Concepts (Just-in-Time):** Chunking tradeoffs, lexical vs. semantic retrieval (BM25 intuition vs. cosine), citation grounding, evaluation sets & failure taxonomy, in-context learning, prior override vs. pattern copying.
- **Independent Challenge:**
  - Design your own retrieval + citation architecture and a small eval set (including unanswerable and adversarial questions) *before* picking any framework.
  - Design an ICL probe where you hypothesize in advance whether shuffling labels, changing example order, or adding distractors will break the model — then test it.
- **Docs & Research:**
  - *Language Models are Few-Shot Learners* (Brown et al., 2020) — short excerpt framing ICL.
  - *Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?* (Min et al., 2022) — key experimental claim (label-space vs. input-label mapping).
- **Measurable Experiments:**
  - Retrieval hit rate & citation accuracy across chunk sizes and lexical-vs-semantic vs. hybrid retrieval.
  - ICL accuracy vs. `k` shots, example ordering, true vs. random labels, and prior-conflicting rules.
- **Definition of Success:**
  - ATLAS v0.2 achieves measured, non-hallucinated answers on your eval set and abstains on unanswerable queries.
  - Exp A produces a reproducible table/plot showing at least one regime where your *prediction* about ICL turned out wrong (and why).
- **Reflection:** Why did the model appear to "learn" without weight updates? When should a system put information in the prompt vs. retrieve it? What did your eval set *miss*?

---

### Sprint 4 — How Models Learn: Weights, Loss & Backpropagation
*Primary Milestone: M2 (start).*

- **Problem to Investigate:** So far, the model is a black box you only prompt. Build a tiny system that genuinely *changes its own behavior* by minimizing error — and compare a linear decision boundary against a nonlinear network.
- **Artifacts / Experiments:**
  - *Eng Track:* Build a small, clean experiment runner + structured JSONL logger (config, seed, metrics, notes) — applying your C# engineering discipline so every future experiment is reproducible and comparable.
  - *Res Track (Exp B — Micro-Learning Engine):* Implement a tiny scalar/tensor MLP with forward pass, loss, manual gradients, and SGD from scratch (NumPy/pure Python) on a problem where a linear model provably fails. Then re-implement it in **PyTorch** and verify gradients match numerically.
- **Concepts (Just-in-Time):** Dot product as learned feature, linear vs. logistic regression (why classical baselines matter), loss landscapes, partial derivatives & chain rule (via small 3-number examples), gradient descent, learning rate instability, nonlinearity (why stacking linear layers collapses), autograd & finite-difference gradient checking.
- **Independent Challenge:**
  - Before coding backprop, derive the gradient update by hand for a 2-layer toy example with real numbers.
  - Diagnose at least two deliberately broken training runs (e.g., dead ReLU, exploding learning rate, unscaled inputs) solely by inspecting loss and gradient norms.
- **Docs & Research:**
  - Read Karpathy's `micrograd` engine source code (to see design, *not* copy line-by-line).
  - PyTorch `autograd` documentation.
  - Short excerpt from *Automatic Differentiation in Machine Learning: a Survey* (Baydin et al.) or Rumelhart et al. (1986) backprop intuition.
- **Measurable Experiments:**
  - Compare linear model vs. MLP decision boundary & accuracy on a nonlinear synthetic dataset.
  - Verify analytical/autograd gradients against finite differences (error $< 10^{-5}$).
  - Sweep learning rate and batch size; plot convergence vs. divergence.
- **Definition of Success:** You can draw a tiny computation graph on paper, compute every backward gradient without looking anything up, explain why SGD moved a specific weight up or down, and match PyTorch's output to your own implementation.
- **Reflection:** What is actually stored in a weight vs. an activation? Where does gradient descent get stuck or oscillate? Why is numerical gradient checking a researcher's unit test?

---

### Sprint 5 — Inside the Transformer: Attention, Activations & Open Weights
*Primary Milestones: M2 (complete) → M3 (start).*

- **Problem to Investigate:** You saw ICL work in Sprint 3 and gradients work in Sprint 4. Now open the hood: how does a Transformer route information across tokens, and what actually happens inside activations when a model follows an in-context pattern?
- **Artifacts / Experiments:**
  - *Eng Track (ATLAS v0.3):* Abstract ATLAS's LLM dependency behind a clean provider interface (analogous to a C# `ILLMClient`) and plug in a local open-weight model (via **Ollama** or **Hugging Face Transformers**). Compare latency, schema adherence, and failure modes against Gemini API on your Sprint 3 eval set.
  - *Res Track (Exp C — Micro-Transformer & Activation Lab):*
    1. Build a minimal decoder-only Transformer (single-block / small multi-head) in PyTorch for a controlled algorithmic task (e.g., associative key–value recall or copy/induction task).
    2. Use raw PyTorch forward hooks first, then **TransformerLens**, to inspect attention maps and residual-stream activations on a small pretrained open-weight model (e.g., GPT-2 small or Qwen-0.5B) running a variant of your Sprint 3 ICL prompt.
- **Concepts (Just-in-Time):** Tokenization & embedding lookup, positional encoding, scaled dot-product attention (`Q`, `K`, `V`), causal masking, residual stream as shared bus, MLP vs. attention roles, logits & softmax/temperature, forward hooks, activation patching intuition, open-weight inference basics.
- **Independent Challenge:**
  - Before reading an attention map, predict *which* token position must attend to *which* previous token to solve your algorithmic recall task.
  - Perturb one token in a pretrained prompt and locate *which layer/head* changes the output logit most sharply (basic causal localization).
- **Docs & Research:**
  - *Attention Is All You Need* (Vaswani et al., 2017) — scaled dot-product & multi-head attention section only.
  - *In-Context Learning and Induction Heads* (Olsson et al., 2022) — core claim & minimal setup.
  - TransformerLens documentation + inspecting GPT-2/Qwen config & layer source in Hugging Face `transformers`.
- **Measurable Experiments:**
  - Does your micro-Transformer generalize to longer sequences or unseen key–value pairs? Where does attention fail?
  - Activation/logit difference across layers when corrupting an ICL demonstration.
  - API vs. local open-weight benchmark on ATLAS v0.3 (latency, JSON validity rate, grounded answer score).
- **Definition of Success:** You can trace tensor shapes end-to-end through one Transformer block without guessing, explain what `Q·K^T / sqrt(d_k)` actually computes numerically, and demonstrate a reproducible activation-level intervention on a real open-weight model.
- **Reflection:** How is attention *different* from a learned weight matrix? In what precise sense does an open-weight model "compute" an in-context update inside its activations?

---

### Sprint 6 — Changing the Weights: SFT, LoRA & Adaptation Economics
*Primary Milestones: M3 (complete) → M4 (start).*

- **Problem to Investigate:** When a small open-weight model fails at a specific task even with good prompts, how little do you need to change inside its weights to fix it — and what else breaks when you do?
- **Artifacts / Experiments:**
  - *Eng Track (ATLAS v0.4):* Pick *one* verified failure mode of your local open-weight model from your Sprint 5 ATLAS eval set (e.g., strict schema extraction, domain terminology, or abstention). Test prompt improvement vs. better retrieval vs. LoRA adaptation on the **exact same eval set**. Keep whichever wins on measured evidence.
  - *Res Track (Exp D — Full Fine-Tune vs. LoRA Anatomy):* Compare full fine-tuning (on a tiny model) vs. **LoRA** across ranks (`r = 1, 4, 16, ...`) and target modules (`q_proj/v_proj` vs. attention+MLP). Measure VRAM, training speed, target-task gain, and **collateral drift** on an unrelated holdout benchmark.
- **Concepts (Just-in-Time):** Supervised fine-tuning (SFT) loss masking (assistant tokens only), low-rank matrix decomposition ($BA$), LoRA scaling ($\alpha / r$), trainable parameter ratios, precision (`fp32`/`bf16`/`fp16`), **CUDA/VRAM basics** (weights vs. gradients vs. optimizer states vs. activations), overfitting small datasets, collateral capability drift.
- **Independent Challenge:**
  - Implement a minimal LoRA wrapper around `nn.Linear` in pure PyTorch *first* (before importing `peft`) so you see exactly how frozen weights + trainable adapters add in the forward pass.
  - Predict the rank `r` at which performance saturates on your task and compare with experiment.
- **Docs & Research:**
  - *LoRA: Low-Rank Adaptation of Large Language Models* (Hu et al., 2021) — parameterization & rank ablation tables.
  - Hugging Face `peft` source code (`LoraLayer`).
  - Optional: *QLoRA* (Dettmers et al., 2023) quantization section if VRAM-constrained.
- **Measurable Experiments:**
  - Target accuracy vs. unrelated holdout accuracy across ranks and target modules.
  - Measured GPU/RAM breakdown (theoretical vs. actual) and update-norm magnitudes.
  - Direct comparison table: Prompt/ICL vs. RAG vs. LoRA on ATLAS's failure mode.
- **Definition of Success:** Your custom PyTorch LoRA layer matches `peft`'s parameter count and behavior, you can account for VRAM usage from first principles, and you have quantitative evidence of the trade-off between task gain and unintended drift.
- **Reflection:** Why do low-rank updates often work surprisingly well? If rank `r = 1` or `4` already fixes a task, what does that imply about how much new information was actually *learned* vs. *reformatted*?

---

### Sprint 7 — Optimization Beyond Labels: RL, Reward Models & Reward Hacking
*Primary Milestone: M4 (complete).*

- **Problem to Investigate:** SFT teaches a model to imitate target text. How does a model learn from *feedback signals* instead — and what happens when the feedback signal is only an imperfect proxy for what you actually want?
- **Artifacts / Experiments:**
  - *Eng Track (ATLAS Eval Hardening):* Build or refine an automated rubric/verifier for ATLAS answers, then intentionally craft "junk" answers that cheat your own evaluator (Goodhart's Law on your own app!).
  - *Res Track (Exp E — Reward Model & Deliberate Reward Hacking):*
    1. Implement a minimal policy-gradient loop (REINFORCE / bandit or simple GRPO-style group advantage) in raw PyTorch on a small verifiable task.
    2. Train a small **reward model** from synthetic preference pairs (`chosen` vs. `rejected`) and optimize a small open-weight policy against it (inspect/compare with **TRL**).
    3. Deliberately plant a flaw in the reward signal (e.g., length correlation, formatting tic, keyword cue) and watch **reward hacking** emerge: proxy reward climbs while true/gold score collapses. Test KL-divergence regularization as a brake.
- **Concepts (Just-in-Time):** SFT vs. RL objective, policy gradient intuition (log-prob × advantage), Bradley–Terry preference loss for reward models, proxy vs. true reward, **reward hacking / Goodhart's Law**, KL penalty to reference policy, online vs. offline preference tuning (DPO contrast).
- **Independent Challenge:**
  - Design the flawed reward scenario *before* training and predict the exact degenerate output the policy will discover.
  - Find the KL coefficient where proxy hacking slows down without freezing learning completely.
- **Docs & Research:**
  - *Training Language Models to Follow Instructions with Human Feedback* (Ouyang et al., 2022) — reward modeling & RLHF objective section.
  - *Scaling Laws for Reward Model Overoptimization* (Gao et al., 2023) — proxy vs. gold reward divergence curves.
  - **TRL** docs & source code for reward/GRPO or DPO trainer (after your raw PyTorch loop).
- **Measurable Experiments:**
  - Plot **proxy reward**, **true/gold reward**, **output length/entropy**, and **KL divergence** over training steps.
  - Compare with vs. without KL penalty across at least 2 seeds.
- **Definition of Success:** You reliably trigger reward hacking in a controlled run, explain *mechanistically* why gradient ascent exploits loopholes, and show the proxy-vs-gold curve bending back under regularization or better verification.
- **Reflection:** How is a flawed RL reward model similar to a flawed *self-supervised objective* during test-time adaptation? (Direct bridge to Sprint 9!)

---

### Sprint 8 — Continual Learning & Catastrophic Forgetting
*Primary Milestone: M5 (part 1).*

- **Problem to Investigate:** If you keep updating a model as new facts or tasks arrive over time, it adapts to the new — and destroys the old. How badly does it forget, and which stabilization strategies actually work under equal compute?
- **Artifacts / Experiments:**
  - *Eng Track (ATLAS v0.5 — Persistent & Temporal Memory):* Now leverage your PostgreSQL strength (`pgvector` + relational/temporal schema) to store evolving facts, provenance, timestamps, and contradictions. Write a clear architectural boundary: *what must live in deterministic database memory vs. inside weights?*
  - *Res Track (Exp F — Sequential Training & Forgetting Curves):* Train a small network / Transformer sequentially across Tasks A → B → C (e.g., changing rules, new entity facts, or shifted distributions). Measure backward transfer (forgetting) and forward transfer. Implement and compare 3 strategies: (1) naive sequential SGD, (2) experience replay buffer, (3) **EWC** (Fisher-weighted penalty) or modular per-task LoRA adapters.
- **Concepts (Just-in-Time):** Stability–plasticity dilemma, catastrophic forgetting, backward vs. forward transfer metrics, experience replay, parameter importance (Fisher information intuition for EWC), parametric vs. non-parametric memory, temporal contradictions & provenance.
- **Independent Challenge:**
  - Before running replay or EWC, measure how tiny a replay buffer (e.g., 1%, 5%, 10% of old data) you need to prevent collapse on Task A.
  - Break your own stabilization method by introducing Task D that *directly contradicts* Task A (when "remembering" is wrong and *updating* is right!).
- **Docs & Research:**
  - *Overcoming Catastrophic Forgetting in Neural Networks* (Kirkpatrick et al., 2017) — EWC intuition & penalty term.
  - *Catastrophic Forgetting in Connectionist Networks* (McCloskey & Cohen, 1989) — framing only.
  - Optional: a recent continual-learning / knowledge-editing-in-LLMs critique (e.g., showing ripple effects of weight edits).
- **Measurable Experiments:**
  - Task A/B/C accuracy matrix over time (training steps) across all 3 methods + joint-training upper bound.
  - Memory/compute cost per method + contradiction-update test.
- **Definition of Success:** You produce a clean forgetting matrix comparing naive updates, replay, EWC/adapters, and the joint-training ceiling — and explicitly articulate when *non-parametric DB memory* (ATLAS) beats *weight updates*.
- **Reflection:** Why is "forgetting" sometimes desirable (belief revision) and sometimes fatal? What happens if you try to learn online with *no* stored replay data?

---

### Sprint 9 — Test-Time Training (TTT) & Adaptive Sequence Models
*Primary Milestones: M5 (complete) → M6 (start).*

- **Problem to Investigate:** Traditional models freeze weights at deployment. Can a small model legitimately adapt its internal parameters *while processing incoming test inputs* — and when does that actually beat simpler baselines like ICL, RAG, or a recurrent hidden state under a **fair compute budget**?
- **Artifacts / Experiments:**
  - *Eng Track (ATLAS Decision Memo):* Write a brutal, evidence-based technical memo answering whether any ATLAS feature (e.g., adapting to a single user's long note stream or specialized jargon) warrants TTT/test-time adaptation vs. your Sprint 8 DB memory + prompt retrieval.
  - *Res Track (Exp G — Tiny TTT vs. The World):* Build a minimal self-supervised inner-loop learner that updates fast/layer weights on test-time input tokens (e.g., masked/next-token or reconstruction proxy). Benchmark head-to-head on **distribution shift** and **long streaming synthetic tasks** against 4 baselines:
    1. Frozen model
    2. In-context / sliding-window attention
    3. Retrieval memory (mini-RAG)
    4. Recurrent hidden-state baseline (GRU/RNN or linear attention)
- **Concepts (Just-in-Time):** Inner loop vs. outer loop learning, self-supervised test-time objectives (why no ground-truth labels are allowed at test time!), fast weights vs. slow weights, TTT-Linear / TTT-MLP hidden-state framing, episodic reset vs. continual carryover, test-time compute/latency accounting, online drift & objective mismatch.
- **Independent Challenge:**
  - Equalize FLOPs or wall-clock latency across TTT and the baseline before declaring a winner.
  - Vary one crucial variable (e.g., inner learning rate, reset vs. accumulate across sequences, or noisy/corrupted test inputs) and find the exact regime where TTT *hurts* performance compared to staying frozen.
- **Docs & Research:**
  - *Test-Time Training with Self-Supervision for Generalization under Distribution Shifts* (Sun et al., 2020) — core algorithm & assumptions.
  - *Learning to (Learn at Test Time): RNNs with Expressive Hidden States* (Sun et al., 2024) — TTT layer math & how hidden state = model weights.
  - Contrast reading (for breadth, not hype): *Fast Weight Programmers* (Schmidhuber, 1992 / Schlag et al., 2021) or *Titans* (Behrouz et al., 2024 — surprise-gated memory) to compare competing ideas for test-time memory.
- **Measurable Experiments:**
  - Accuracy vs. sequence length / shift severity across all 5 setups.
  - Wall-clock latency & FLOPs per token vs. accuracy.
  - Reset vs. persistent fast weights under stream switching (links directly back to Sprint 8 forgetting!).
- **Definition of Success:** A reproducible, compute-fair benchmark showing *at least one regime where TTT beats your frozen/ICL/RAG baselines* and *at least one regime where it loses badly* — with a mechanistic explanation for both.
- **Reflection:** When is a TTT inner-loop objective just a covert proxy that can get "reward hacked" on noisy test data? What happens if you combine TTT with external retrieval or surprise gating?

---

### Sprint 10 — Paper Reproduction, Critique & Original Hypothesis Investigation
*Primary Milestones: M6 & M7.*

- **Problem to Investigate:** Stop following someone else's problem statement. Pick an open question in adaptive AI, memory, post-training, or model architecture — reproduce one published claim at small scale, stress-test it until it bends, and then test a hypothesis *you* formulated.
- **Artifacts / Experiments:**
  - *Stage 1 — Reproduction & Critique:* Choose one recent paper (not limited to TTT — could be surprise-gated memory, linear/recurrent hybrids, activation steering, LoRA merging, test-time compute scaling, or RL with verifiable rewards). Reproduce one key table or curve at scaled-down compute and document at least one unstated sensitivity or failure mode.
  - *Stage 2 — Original Mini-Investigation:* Write a 1-page pre-registered hypothesis proposal (question, mechanism, competing hypothesis, strong baseline, falsification criteria) *before* coding. Example directions (yours to replace):
    - *Surprise-gated vs. uniform test-time weight updates* under mixed clean/noisy streams.
    - *Hybrid external retrieval + local fast-weight updates* vs. either alone for evolving contradictory facts.
    - *Activation steering vs. rank-1 LoRA vs. ICL* for rapid behavioral adaptation and forgetting.
  - *Eng Track (Optional):* Only promote tooling into ATLAS if it genuinely speeds up your own research workflow (e.g., paper ingestion, claim-vs-evidence indexing, experiment search). No mandatory Docker/Redis checklist unless you want it.
- **Concepts (Just-in-Time):** Experimental controls & confounds, multi-seed variance & error bars, ablation design, fair baseline tuning, distinguishing positive/negative/inconclusive results, scientific writing.
- **Independent Challenge:** You pick the paper, design the ablation, tune the baseline *as hard as you tune your own idea*, and write up negative results honestly if your hypothesis fails.
- **Docs & Research:**
  - Your chosen primary papers from arXiv.
  - *Troubling Trends in Machine Learning Scholarship* (Lipton & Steinhardt, 2018) — checklist against self-deception and sloppy claims.
- **Measurable Experiments:** Minimum 3 controlled seeds, fair baseline tuning, clear ablation table removing your proposed change, runtime/memory accounting.
- **Definition of Success:** A standalone, reproducible repo + honest technical report that someone else could re-run to verify your claim (whether your hypothesis succeeded *or* was falsified).
- **Reflection:** What assumption did you catch yourself wanting to be true? What follow-up experiment would change your mind?

---

## 6. Why This Sequence (And What Was Cut or Deferred)

1. **ICL *before* internals (S3 → S5):** Seeing a frozen model "learn" in-context creates a genuine puzzle *before* you study attention. When you inspect induction heads in Sprint 5, you're answering a question you already care about.
2. **Manual backprop *before* PyTorch/LoRA/TTT (S4 → S6 → S9):** You cannot debug gradient explosions, low-rank adapters, or inner-loop TTT without first computing gradients by hand on small numbers.
3. **Reward hacking *before* TTT (S7 → S9):** TTT relies on a self-supervised proxy objective with no labels. Seeing RL reward hacking in Sprint 7 equips you to spot when TTT optimizes the *wrong thing* at test time.
4. **Catastrophic forgetting *before* TTT (S8 → S9):** Prevents naive hype around online weight updates by measuring how fragile sequential parameter updates really are.
5. **Cut/deferred from the earlier syllabus:**
   - Standalone Pandas/XGBoost tabular ML sprint (replaced with a tight linear-vs-MLP comparison in Sprint 4).
   - Mandatory Knowledge Graph / Agent / FastAPI / Redis / Docker sprints (no longer block model internals; Postgres temporal memory enters in Sprint 8 where it directly contrasts with parametric weights).
   - Early paper-reading moratorium (removed; targeted paper excerpts begin in Sprint 3).

