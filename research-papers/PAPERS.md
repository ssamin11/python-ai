# Paper Library

Papers are introduced **when the learner has hit the problem they address**, not before. Method: [study-paper skill](../.agents/skills/study-paper/SKILL.md). Schedule: [LEARNING_PATH.md](../LEARNING_PATH.md).

arXiv titles, publication pages and code links were checked on 2027-01-01, except where noted.

**Depth**
- **Work through:** key sections, discussion and an experiment.
- **Sections:** only the parts that answer the day's problem.
- **Skim:** abstract, figures and conclusion.

## Core papers

| Day | Paper | Depth | Why then |
|---|---|---|---|
| 2 | Rosenblatt (1958), [The Perceptron](https://doi.org/10.1037/h0042519) ¹ | Skim | You will have just hit its limit with XOR |
| 5 | Rumelhart, Hinton, Williams (1986), [Learning Representations by Back-Propagating Errors](https://www.nature.com/articles/323533a0) ([PDF](https://www.cs.toronto.edu/~hinton/absps/naturebp.pdf)) | **Work through** | You will have derived the idea yourself |
| 9 | Kingma, Ba (2014), [Adam](https://arxiv.org/abs/1412.6980) | Sections | You will implement the algorithm |
| 10 | He et al. (2015), [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) | Sections | It answers that day's training failure |
| 11 | Zhang et al. (2016), [Understanding Deep Learning Requires Rethinking Generalization](https://arxiv.org/abs/1611.03530) ² | Sections | You will have made a network memorize noise |
| 12 | LeCun et al. (1998), [Gradient-Based Learning Applied to Document Recognition](https://doi.org/10.1109/5.726791) ([PDF](http://vision.stanford.edu/cs598_spring07/papers/Lecun98.pdf)) | Sections | Why convolution suits images |
| 12 | Krizhevsky, Sutskever, Hinton (2012), [ImageNet Classification with Deep CNNs](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) | Skim | What data and compute changed |
| 17 | Vaswani et al. (2017), [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | **Work through** | You will already have built attention |
| 20 | Devlin et al. (2018), [BERT](https://arxiv.org/abs/1810.04805) | Skim | Contrast an encoder with GPT |
| 21 | Brown et al. (2020), [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) | Sections | Test its in-context learning claims |
| 21 | Olsson et al. (2022), [In-context Learning and Induction Heads](https://arxiv.org/abs/2209.11895) ([web version](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html)) ² | Sections | A possible mechanism behind in-context learning |
| 23 | Hu et al. (2021), [LoRA](https://arxiv.org/abs/2106.09685) | **Work through** | You will vary the rank yourself |
| 24 | Ouyang et al. (2022), [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155) | Sections | Why helpful differs from merely fluent |
| 24 | Rafailov et al. (2023), [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) ² | Optional skim | Preference tuning without a separate reward model |
| 25 | Lewis et al. (2020), [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401) | Sections | Compare it with your ATLAS version |

¹ The DOI blocked the automated check. Confirm it in a browser; access may be paywalled.
² Added to the learner's original list.

## Recent research: Day 26 onward

Survey one or two papers per track, then go deep on **one** track the learner chooses.

### Reasoning and inference-time computation

| Paper | Status | Small-scale route |
|---|---|---|
| Snell et al., [Scaling LLM Test-Time Compute Optimally](https://arxiv.org/abs/2408.03314) | arXiv 2024; [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b623663fd9b874366f3ce019fdfdd44-Abstract-Conference.html) | Best-of-N on a small model: accuracy vs tokens spent |
| [PaCoRe](https://arxiv.org/abs/2601.05593) | [ACL 2026](https://aclanthology.org/2026.acl-long.1253/); [code](https://github.com/stepfun-ai/PaCoRe) | Too large to train here. Imitate with parallel sampling and a merge step |
| Scalena et al., [EAGer](https://arxiv.org/abs/2510.11170) | arXiv 2025; [ICML 2026](https://proceedings.mlr.press/v306/scalena26a.html); [code](https://github.com/DanielSc4/EAGer) | Good fit, needs no training: does token entropy predict where branching helps? |

Questions: Why does extra computation help? Can a model tell when it needs more? Is parallel better than longer? What does each gain cost?

### Test-time training and adaptation

| Paper | Status | Small-scale route |
|---|---|---|
| Sun et al., [Learning to (Learn at Test Time)](https://arxiv.org/abs/2407.04620) | arXiv 2024; [ICML 2025](https://proceedings.mlr.press/v267/sun25h.html) | Toy version: a hidden state that is a small linear model |
| Gozeten et al., [Test-Time Training Provably Improves Transformers as In-context Learners](https://arxiv.org/abs/2503.11842) | [ICML 2025](https://proceedings.mlr.press/v267/gozeten25a.html) | One gradient step on context examples vs none. The theory is heavy |

Questions: How do changed activations differ from changed parameters? When does temporary learning help, and when does it cause forgetting or instability?

This is one track among four, not the destination.

### Interpretability

| Paper | Status | Small-scale route |
|---|---|---|
| Elhage et al. (2022), [Toy Models of Superposition](https://arxiv.org/abs/2209.10652) ([web version](https://transformer-circuits.pub/2022/toy_model/index.html)) ² | arXiv and web article | **Read first in this track.** Small enough for a CPU |
| Shi et al., [Route Sparse Autoencoder](https://arxiv.org/abs/2503.08200) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.346); [code](https://github.com/swei2001/RouteSAEs) | Train a small sparse autoencoder on GPT-2 activations |
| Wang et al., [DLM-Scope](https://arxiv.org/abs/2602.05859) | [ICML 2026](https://proceedings.mlr.press/v306/wang26cr.html) | Read only. Needs diffusion language model background |

Questions: What is represented inside a network? How does it change across layers? Does a readable feature actually cause behavior?

### Agent reliability and evaluation

| Paper | Status | Small-scale route |
|---|---|---|
| Kapoor et al., [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977) | arXiv 2025; [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0928f924a344aaebbb7f6cd8d56e34c-Abstract-Conference.html) | Study its failure analysis. The full evaluation cost about $40,000 |
| Yuan et al., [Verifiable Process Rewards](https://arxiv.org/abs/2605.10325) | **Preprint:** no venue found; [code](https://github.com/thu-nics/VPR) | Repo includes Tic-Tac-Toe and Sudoku: compare step-level with outcome-only checking |

Questions: Why do good benchmark scores not guarantee reliability? How can intermediate steps be checked?

## Adding a paper

Follow the selection rules in the [study-paper skill](../.agents/skills/study-paper/SKILL.md), then add a row with its link, verified status, depth, reason, and a small experiment.
