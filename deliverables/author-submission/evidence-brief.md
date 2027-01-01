# Evidence Brief: Published External Source Paper (`PILOT` / EMNLP 2025 Findings)

> **Purpose:** Verified body-only evidence base prepared for Step 2 isolated evaluations of skills `03-abstract`, `01-title`, and `02-keywords` in the Author Submission deliverable (`deliverables/author-submission/`). Every claim, parameter, table entry, and limitation below is drawn strictly from Sections 1–7 and Appendices C–D of the cited published paper.

---

## 1. Source Attribution & Anonymization Notice

- **Publicly Published Source:** Panda, Magazine, Devaguptapu, Takemori, and Sharma (2025), *Findings of the Association for Computational Linguistics: EMNLP 2025*, pp. 23934–23949 (November 4–9, 2025).
- **External-Source Attribution:** This document summarizes an external, publicly published, citable research paper used strictly as the empirical evidence source for evaluating the `ResearchMethodology2` writing and auditing skills (`03-abstract`, `01-title`, and `02-keywords`). None of the experiments, datasets, proofs, or empirical findings reported herein are claimed as the student's own original research.
- **Privacy & Integrity Notice:** All author email addresses have been omitted, and no private or personal data are included. No unverified DOIs, external URLs, unpublished figures, or fabricated values are introduced.
- **Withheld Original Abstract:** The source paper's original published abstract is intentionally excluded from this brief so that Step 2 (`03-abstract`) drafts an original BPMRC abstract solely from the verified body evidence below.

---

## 2. Research Problem, Gap & Research Questions

### 2.1 Core Problem (Sec. 1)

Deploying large language models (LLMs) requires balancing response quality against heterogeneous proprietary API pricing and open-source inference costs. Routing all queries to frontier large models is cost-prohibitive, whereas relying exclusively on smaller models degrades performance on complex reasoning queries.

### 2.2 Limitations of Prior Routing Work (Sec. 1, Sec. 6)

- **Static model compression** (pruning, quantization, LoRA, and distillation) modifies model size or capacity globally and cannot adapt per query at inference time.
- **Predictive supervised routers** (e.g., HybridLLM, GraphRouter, FORC, TensorOpera Router, and OptLLM) require exhaustive all-LLM inference on every training query to obtain optimal routing labels and struggle to adapt under shifting query distributions.
- **Prior bandit routing** (MetaLLM) focused on classification tasks with a fixed cost-performance trade-off rather than explicit online budget guarantees across heterogeneous generative queries.

### 2.3 Research Questions (Synthesized Strictly from Sec. 1, Sec. 2.1, Sec. 3.1.3, and Sec. 5)

- **RQ1:** Can formulating LLM routing as a contextual multi-armed bandit (CMAB) problem initialized with offline human preference priors (`PILOT`) outperform contextual bandit baselines—and remain competitive with supervised routing under query distribution shifts—using only partial bandit feedback?
- **RQ2:** Can coupling `PILOT` with an online multi-choice knapsack (`ON-MCKP`) cost policy maximize cumulative response quality while adhering to user-specified cost budgets `B` across `Q` queries, with low routing latency overhead?
- **RQ3:** How sensitive and robust is `PILOT` to alternative query embedding models, noisy bandit feedback, the exploration hyperparameter `α` (`alpha`), and query complexity?

---

## 3. Methodology & Experimental Setup (Body Evidence — Sec. 2 & Sec. 3)

### 3.1 Study Design

Controlled empirical benchmark experiment paired with theoretical regret analysis. Generalizability is explicitly **Tier 1** (bounded to offline benchmark simulation rather than live production traffic).

### 3.2 Formal Problem Formulation (Sec. 2.1)

Given a pool of `k` black-box LLMs `L = {l_1, ..., l_k}` and a sequence of queries `t = 1..Q`, at each step `t` the router selects a single LLM `l` and observes only that selected model's scalar or binary reward `r_t ∈ [0, 1]` and token cost `C_t^l ≥ 0`. The objective is to maximize cumulative reward `∑ r_t` subject to the total budget constraint `∑ C_t^{M(q_t)} ≤ B`.

### 3.3 Proposed Framework: `PILOT` + Online Cost Policy

`PILOT` (*Preference-prior Informed LinUCB fOr Adaptive RouTing*) combines offline preference-prior pretraining, online bandit learning, and a budget-aware online cost policy:

1. **Offline Two-Phase Pretraining (Sec. 2.2.1):**
   - Trained on a subset of **ChatArena** human preference data filtered to pairwise comparisons in which both LLMs belong to the 11-model evaluation pool.
   - **Phase 1:** Learns a linear query projection `ψ(q) = W·φ(q) + b` via cosine-distance triplet loss using token-cost-based hard negatives.
   - **Phase 2:** Freezes `W` and `b`, and learns LLM embeddings `θ_i^{pref}` via binary cross-entropy.
2. **Online Bandit Learning & Theoretical Regret Result (Sec. 2.2.2, Prop. 2.1 / App. C.1):**
   - Models expected reward as the cosine similarity between unit-normalized query and LLM embeddings.
   - Extends `LinUCB` via online ridge regression initialized at `A_a^0 = λ_a · I` and `b_a^0 = λ_a · θ_a^{pref}`, where `λ_a` is the inverse of arm `a`'s pretraining accuracy.
   - **Theoretical result (Prop. 2.1 / App. C.1):** Preference-prior informed OFUL (`PI-OFUL`) achieves a smaller cumulative regret bound than standard OFUL whenever `‖θ^{pref} − θ*‖ ≤ ‖θ*‖`.
3. **Online Cost Policy (Sec. 2.2.3, Alg. 2–3):**
   - Modeled as an **Online Multi-Choice Knapsack Problem (`ON-MCKP`)** solved with the **ZCL threshold algorithm**, augmented with finite-horizon binning (`N = ⌈Q/S⌉` bins, bin budget `B/N`) and unused-budget spillover across bins.
   - Input token counts are measured directly from the incoming query; output token counts are estimated using each LLM's mean output token count from the tuning partition.

### 3.4 Evaluation Benchmark, Splits, Embedders & Baselines (Sec. 3.1)

| Component | Verified Specification |
| :--- | :--- |
| **Dataset** | `RouterBench`: `36,497` samples spanning `64` tasks across **MMLU**, **HellaSwag**, **GSM8K**, **Winogrande**, **ARC Challenge**, **MTBench**, and **MBPP**. |
| **LLM Pool (`k = 11`)** | **6 open-source:** Llama-70B-chat, Mixtral-8x7B-chat, Yi-34B-chat, Code Llama-34B, Mistral-7B-chat, WizardLM-13B. **5 proprietary:** GPT-4, GPT-3.5-turbo, Claude-instant-v1, Claude-v1, Claude-v2. |
| **Data Partitions** | `1,000` samples reserved for hyperparameter tuning; remaining samples split `10:1` into a learning bucket and a held-out deployment bucket. |
| **Tuned Hyperparameters** | `alpha ∈ {1, 1.5, 2, 5, 10}` for `PILOT` and `LinUCB`; window size `∈ {10, 50, 100, 500}` for `Epoch-Greedy`. |
| **Query Embedders** | OpenAI `text-embedding-3-small` (primary); `Instructor-XL` (sensitivity analysis). |
| **Baselines** | All-to-one single-LLM routers; contextual bandits (`LinUCB`, `Epoch-Greedy`, `Explore Only`, `Random Policy`, all sharing the same online cost policy for fair comparison); fixed/spillover `B/Q` cost policies; retrospective offline hindsight policy `P − λ·C`; deterministic supervised binary router `HybridLLM` (App. D.1); `RouteLLM` for offline preference prediction (App. D.3). |

---

## 4. Verified Quantitative & Qualitative Findings (Sec. 4, Sec. 5, App. D)

### 4.1 Headline Routing Performance (Sec. 4, Fig. 3)

- **Multi-task, multi-LLM routing (`RouterBench`, Sec. 4, Fig. 3b):** `PILOT` achieved **`93%` of GPT-4's performance at `25%` of GPT-4's cost**, consistently outperforming all contextual bandit baselines in both deployment performance and cumulative regret.
- **Single-task, multi-LLM routing (`MMLU`, Sec. 4, Fig. 3a):** `PILOT` achieved **`86%` of GPT-4's performance at `27%` of GPT-4's cost**, and outperformed all contextual bandit baselines across learning bucket sizes of `10%`, `40%`, `60%`, and `100%`.

### 4.2 Online vs. Offline Hindsight Cost Policy (Table 1, Sec. 5.2)

Comparison of the retrospective offline hindsight policy (`P − λ·C`) against `PILOT` (with `ON-MCKP` online cost policy) across four budgets:

| Budget | Offline Hindsight (`P − λ·C`) | `PILOT` | Difference Reported in Table 1 | Notes |
| :---: | :---: | :---: | :---: | :--- |
| `$0.25` | `0.6079` | `0.6557` | `+0.0478` | `PILOT` exceeds offline hindsight |
| `$0.50` | `0.6602` | `0.6840` | `+0.0238` | `PILOT` exceeds offline hindsight |
| `$1.00` | `0.7265` | `0.7240` | `−0.0025` | Slight deficit vs. offline hindsight at this budget |
| `$1.50` | `0.7740` | `0.7814` | `+0.0073` *(printed)* | Raw difference of rounded values is `+0.0074` |

### 4.3 Routing Latency Overhead on `MMLU` (Table 2, Sec. 5.3)

| Query Embedder | Avg. Routing Time | Avg. GPT-4 Inference Time | Speed Ratio (from Table 2 Values) |
| :--- | :---: | :---: | :---: |
| `Instructor-XL` | `0.065 s` | `2.5 s` | `~38.5×` faster |
| OpenAI `text-embedding-3-small` | `0.239 s` | `2.5 s` | `~10.5×` faster |

*(See Section 6, Discrepancy 1, regarding the reversed prose pairing in Sec. 5.3.)*

### 4.4 Qualitative Task Specialization (Sec. 5.1)

Observed routing allocations across representative tasks:
- **MMLU:** `90%` of queries routed to GPT-4.
- **ARC Challenge:** `89.4%` of queries routed to GPT-4.
- **MBPP (coding):** `28%` of queries routed to Claude models.
- **GSM8K (math):** `94%` of queries routed to Claude-v1.

### 4.5 Robustness, Ablations & Secondary Analyses (Sec. 5.4, App. D)

- **Embedding Sensitivity (Sec. 5.4):** `PILOT` maintains stronger performance over contextual bandit baselines when substituting `Instructor-XL` in place of OpenAI `text-embedding-3-small`.
- **Binary Routing & Distribution Shift (App. D.1):** Without full supervision, `PILOT` performs on par with or occasionally surpasses deterministic `HybridLLM` on GPT-4/Mistral-7B and GPT-4/Mixtral-8x7B pairings, and adapts better following an MMLU-to-GSM8K query distribution shift evaluated over `5,000` steps post-drift.
- **Query Complexity Routing at `$4` Budget (Table 4, App. D.2 — Evol Complexity, Mann-Whitney U Test):**
  - `PILOT` routes significantly more complex queries to GPT-4 on both binary pairs: `QC = 2.64, p = 0.004` (GPT-4/Mistral-7B) and `QC = 2.75, p = 5e-37` (GPT-4/Mixtral-8x7B).
  - `LinUCB` does not reach `p < 0.05` on either pair: `QC = 2.61, p = 0.06` (GPT-4/Mistral-7B) and `QC = 2.62, p = 0.05` (GPT-4/Mixtral-8x7B).
- **Offline Preference Prediction (App. D.3):** Evaluated on `500` unseen ChatArena samples, `PILOT` achieves `65.0%` accuracy compared with `RouteLLM` at `63.6%`.
- **Synthetic Binary Feedback Noise on `MMLU` at `$1` Budget (Table 5, App. D.5):**

| Noise Level | Avg. Deployment Reward | Absolute Change vs. `0%` | Relative Change vs. `0%` |
| :---: | :---: | :---: | :---: |
| `0%` | `0.761` | — | — |
| `1%` | `0.750` | `−0.011` (`−1.1` pp) | `−1.45%` |
| `3%` | `0.740` | `−0.021` (`−2.1` pp) | `−2.76%` |
| `5%` | `0.730` | `−0.031` (`−3.1` pp) | `−4.07%` |

*(See Section 6, Discrepancy 2, regarding the `"less than 4%"` summary in App. D.5 prose.)*

- **Pretraining + Online Ablation on `RouterBench` (Table 6, App. D.6.1):**

| Variant | `$1` | `$1.5` | `$2` | `$3` |
| :--- | :---: | :---: | :---: | :---: |
| Pre-trained router alone | `0.34` | `0.34` | `0.35` | `0.38` |
| Pre-trained + `10%` Online | `0.61` | `0.61` | `0.63` | `0.65` |
| `PILOT` | `0.63` | `0.66` | `0.69` | `0.73` |
| `LinUCB` | `0.60` | `0.63` | `0.64` | `0.68` |

---

## 5. Explicit Study Limitations & Scope Boundaries (Sec. 7 & Experimental Context)

- **Decoupled Budget Enforcement:** Budget constraints are enforced only during deployment and are decoupled from Algorithm 1's online bandit learning phase; integrating budget-constrained online learning is explicitly deferred to future work.
- **Single-Turn Evaluation Only:** Empirical experiments evaluate single-turn queries only; multi-turn conversational routing is deferred to future work.
- **Offline Simulation & Statistical Reporting Boundaries:** Evaluation relies on offline benchmark simulation (`RouterBench` and a filtered `ChatArena` subset) with output token lengths estimated from tuning-partition averages rather than live production traffic. Headline multi-LLM routing curves do not report formal statistical significance tests; only Table 4 reports Mann-Whitney U p-values.

---

## 6. Audited Source-Paper Discrepancies (Integrity Log for Downstream Skills)

- **Discrepancy 1 (Table 2 vs. Sec. 5.3 Prose — Reversed Latency Pairing):** Table 2 reports an average routing time of `0.065 s` for `Instructor-XL` (`~38.5×` faster than `2.5 s` GPT-4 inference) and `0.239 s` for OpenAI `text-embedding-3-small` (`~10.5×` faster). However, Sec. 5.3 prose inadvertently reverses the pair (`"10x and 38x faster ... when using Instructor-XL & OpenAI embeddings, respectively"`). **Rule for downstream skills:** Rely strictly on Table 2's raw values (`0.065 s` / `0.239 s`) and do not repeat the swapped multiplier prose.
- **Discrepancy 2 (Table 5 vs. App. D.5 Prose — Absolute vs. Relative Noise Drop):** At `5%` synthetic binary feedback noise on `MMLU` (`$1` budget), Table 5 shows average reward declining from `0.761` to `0.730`, which is a `−0.031` absolute drop (`−3.1` percentage points) and a **`−4.07%` relative drop**. App. D.5 prose summarizes this as `"drops by less than 4%"`. **Rule for downstream skills:** Explicitly distinguish absolute/percentage-point drops from relative percentages if citing Table 5.
- **Minor Rounding Note (Table 1 at `$1.50`):** Table 1 prints a difference of `+0.0073` between `0.7740` and `0.7814`, whereas the raw difference of the printed four-decimal values is `+0.0074`. Downstream skills citing this cell should note the printed figure accurately or preserve the raw pair (`0.7740` vs. `0.7814`).
