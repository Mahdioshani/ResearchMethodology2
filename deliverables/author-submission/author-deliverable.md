# Author Submission Deliverable: Title, Abstract & Keywords (`ResearchMethodology2`)

> **Pipeline Executed:** Isolated 3-pass writing-order evaluation (`03-abstract` → `01-title` → `02-keywords`, all `v1.2.0`) grounded strictly in [evidence-brief.md](./evidence-brief.md). Companion workflow and reproduction instructions: [EXECUTION_GUIDE.md](./EXECUTION_GUIDE.md).

---

## 1. Header & Final Author Deliverables (Title, Abstract, Keywords)

### Source Attribution & Anonymization Notice

- **External Published Evidence Source:** Panda, Magazine, Devaguptapu, Takemori, and Sharma (2025), *Findings of the Association for Computational Linguistics: EMNLP 2025*, pp. 23934–23949 (November 4–9, 2025).
- **Attribution Boundary:** This submission evaluates the `ResearchMethodology2` writing and auditing skills (`03-abstract`, `01-title`, and `02-keywords`) on an external, publicly published, citable research paper. None of the underlying experiments, proofs, datasets, or empirical results are claimed as the student's own original research.
- **Privacy & Integrity Hygiene:** All author email addresses and personal data are omitted. No unverified DOIs, external URLs, fabricated metrics, or unverified controlled-vocabulary codes are included. The published paper's original abstract was withheld from [evidence-brief.md](./evidence-brief.md) so `03-abstract` drafted freshly from Sections 1–7 and Appendices C–D, and the published paper's exact title was excluded from verbatim reuse in `01-title`.

### Final Title

**Single-Turn LLM Routing via Preference-Prior Contextual Bandits and Online Knapsack Budgeting: Offline RouterBench Simulation**

- **Verified Length:** `14` whitespace-delimited words (`16` hyphen-split tokens) — within `venue_word_limit` (`16`; `10–16` word guideline).
- **Claim Tier & Alignment Confidence:** Tier 1 (bounded strictly to offline single-turn benchmark simulation) · `VERIFIED`.

### Final Abstract

Deploying large language models (LLMs) balances quality against costs, yet static compression lacks per-query adaptability and supervised routers require exhaustive labels. This study investigates whether a preference-prior-informed contextual bandit with online knapsack budgeting outperforms bandit baselines under partial feedback and budgets. Using offline simulation, we pretrained embeddings on filtered ChatArena human-preference pairs, initialized ridge-regression parameters from inverse-accuracy-weighted priors, and enforced deployment budgets via a binned threshold policy. On RouterBench (36,497 samples, 64 tasks, 11 LLMs), the bandit achieved 93% of GPT-4 performance at 25% of its cost, surpassing bandit baselines. It exceeded offline hindsight at $0.25, $0.50, and $1.50 (0.0025 deficit at $1.00). Single-task routing averaged 0.065 (Instructor-XL) and 0.239 seconds (text-embedding-3-small) versus 2.5 for GPT-4; 5% binary feedback noise lowered reward from 0.761 to 0.730 (−3.1 percentage points, −4.07% relative). These findings suggest such routing may lower offline single-turn costs, pending budget-integrated learning and live validation.

- **Verified Length:** `147` whitespace-delimited words — strictly within the `50–150` word limit (unstructured single-paragraph BPMRC prose).

### Final Keywords *(Suggested Indexing Terms)*

Large Language Models, Human Preferences, Partial Feedback, Model Selection, LinUCB, Ridge Regression, Regret Analysis

- **Count & Status:** `7` terms (target: `5–7`; ACL/EMNLP US English). Explicitly labeled **suggested indexing terms** (no verified controlled vocabulary supplied; zero ACM CCS, IEEE, or MeSH codes assigned).

---

## 2. Summary of Research Questions, Methodology, Verified Findings & Evidence Used

All evidence below traces strictly to [evidence-brief.md](./evidence-brief.md) (Sections 1–6).

### 2.1 Research Questions (`evidence-brief.md` Sec. 2.3)

- **RQ1:** Can formulating LLM routing as a contextual multi-armed bandit (CMAB) problem initialized with offline human preference priors (`PILOT`) outperform contextual bandit baselines—and remain competitive with supervised routing under query distribution shifts—using only partial bandit feedback?
- **RQ2:** Can coupling `PILOT` with an online multi-choice knapsack (`ON-MCKP`) cost policy maximize cumulative response quality while adhering to user-specified cost budgets `B` across `Q` queries, with low routing latency overhead?
- **RQ3:** How sensitive and robust is `PILOT` to alternative query embedding models, noisy bandit feedback, the exploration hyperparameter `α` (`alpha`), and query complexity?

### 2.2 Methodology (`evidence-brief.md` Sec. 3)

- **Design:** Controlled empirical benchmark experiment with theoretical regret analysis (Tier 1, bounded to offline single-turn benchmark simulation).
- **Framework (`PILOT` + `ON-MCKP`):**
  - *Offline two-phase pretraining (Sec. 2.2.1):* Filtered `ChatArena` pairwise human preference data (both LLMs in the 11-model pool); Phase 1 learns linear query projection `ψ(q) = W·φ(q) + b` via cosine-distance triplet loss with token-cost hard negatives; Phase 2 freezes `W, b` and learns LLM embeddings `θ_i^{pref}` via binary cross-entropy.
  - *Online bandit learning & theory (Sec. 2.2.2, Prop. 2.1 / App. C.1):* Extends `LinUCB` with online ridge regression initialized at `A_a^0 = λ_a · I`, `b_a^0 = λ_a · θ_a^{pref}` (`λ_a` = inverse pretraining accuracy). `PI-OFUL` achieves a smaller cumulative regret bound than standard OFUL whenever `‖θ^{pref} − θ*‖ ≤ ‖θ*‖`.
  - *Online cost policy (Sec. 2.2.3, Alg. 2–3):* `ON-MCKP` solved with the ZCL threshold algorithm augmented with finite-horizon binning (`N = ⌈Q/S⌉`, bin budget `B/N`) and unused-budget spillover; output tokens estimated from tuning-set means.
- **Benchmark, Splits, Embedders & Baselines (Sec. 3.1):** `RouterBench` (`36,497` samples, `64` tasks across MMLU, HellaSwag, GSM8K, Winogrande, ARC Challenge, MTBench, and MBPP) covering `11` LLMs (`6` open-source, `5` proprietary); `1,000` tuning samples, remaining data split `10:1` (learning / deployment); query embedders OpenAI `text-embedding-3-small` (primary) and `Instructor-XL` (sensitivity); compared against all-to-one, bandit (`LinUCB`, `Epoch-Greedy`, `Explore Only`, `Random Policy`), fixed/spillover `B/Q`, offline hindsight `P − λ·C`, `HybridLLM`, and `RouteLLM`.

### 2.3 Verified Headline, Secondary Findings & Limitations (`evidence-brief.md` Sec. 4–5)

| Evidence Item | Verified Finding | Source in Brief |
| :--- | :--- | :--- |
| Multi-task routing (`RouterBench`) | `93%` of GPT-4 performance at `25%` of GPT-4 cost; consistently outperformed bandit baselines (no p-values reported). | Sec. 4.1 (Fig. 3b) |
| Single-task routing (`MMLU`) | `86%` of GPT-4 performance at `27%` of GPT-4 cost; outperformed bandit baselines at `10%`, `40%`, `60%`, and `100%` learning bucket sizes. | Sec. 4.1 (Fig. 3a) |
| Online vs. offline hindsight (`P − λ·C`) | `$0.25`: `0.6557` vs. `0.6079` (`+0.0478`); `$0.50`: `0.6840` vs. `0.6602` (`+0.0238`); **`$1.00`: `0.7240` vs. `0.7265` (`−0.0025` deficit)**; `$1.50`: `0.7814` vs. `0.7740` (`+0.0073` printed; raw diff `+0.0074`). | Sec. 4.2 (Table 1) |
| Routing latency (`MMLU`) | `Instructor-XL`: `0.065 s` vs. `2.5 s` GPT-4 inference (`~38.5×`); OpenAI `text-embedding-3-small`: `0.239 s` vs. `2.5 s` (`~10.5×`). | Sec. 4.3 (Table 2) |
| Task specialization | `90%` of MMLU and `89.4%` of ARC Challenge → GPT-4; `28%` of MBPP → Claude models; `94%` of GSM8K → Claude-v1. | Sec. 4.4 (Sec. 5.1) |
| Robustness & secondary analyses | Stronger under `Instructor-XL`; on par with/surpasses `HybridLLM` and adapts better over `5,000` steps after MMLU-to-GSM8K shift; Mann-Whitney U query complexity at `$4` (`PILOT`: `QC = 2.64, p = 0.004` and `QC = 2.75, p = 5e-37` vs. `LinUCB`: `p = 0.06`, `p = 0.05`); `500`-sample ChatArena preference prediction `65.0%` vs. `RouteLLM` `63.6%`; `5%` binary feedback noise on MMLU at `$1`: `0.761 → 0.730` (`−0.031` / `−3.1` pp / `−4.07%` relative); `RouterBench` pretraining + online ablation (`$1, $1.5, $2, $3`): `PILOT` `0.63/0.66/0.69/0.73` vs. `LinUCB` `0.60/0.63/0.64/0.68`, Pre-trained+`10%` `0.61/0.61/0.63/0.65`, Pre-trained alone `0.34/0.34/0.35/0.38`. | Sec. 4.5 (Sec. 5.4, App. D, Tables 4–6) |
| Scope limitations | Deployment-only budget enforcement (decoupled from Alg. 1 online learning); single-turn queries only; offline simulation with tuning-mean output-token estimates; headline multi-LLM curves omit formal significance tests (only Table 4 reports Mann-Whitney U p-values). | Sec. 5 (Sec. 7) |

### 2.4 Audited Source-Paper Discrepancies Avoided (`evidence-brief.md` Sec. 6)

1. **Discrepancy 1 (Table 2 vs. Sec. 5.3 Prose):** Sec. 5.3 prose swaps the latency multipliers (`"10x and 38x faster ... Instructor-XL & OpenAI embeddings, respectively"`), whereas Table 2 records `0.065 s` (`~38.5×`) for `Instructor-XL` and `0.239 s` (`~10.5×`) for `text-embedding-3-small`. All downstream outputs use Table 2's raw values (`0.065` and `0.239 seconds`) and omit the swapped multiplier prose.
2. **Discrepancy 2 (Table 5 vs. App. D.5 Prose):** App. D.5 prose summarizes the `5%` noise drop (`0.761 → 0.730`) as `"drops by less than 4%"`, whereas the relative drop is `−4.07%` and the absolute drop is `−0.031` (`−3.1` percentage points). Pass 1 explicitly states both `−3.1 percentage points` and `−4.07% relative`.

---

## 3. Complete Isolated Skill Outputs (`03-abstract`, `01-title`, `02-keywords`)

Each pass executed sequentially in an isolated read-only subagent seeing only its own `SKILL.md` (`v1.2.0`) and the routed inputs from [evidence-brief.md](./evidence-brief.md) (plus upstream approved artifacts). The three outputs below are reproduced **unedited and verbatim** in each skill's exact Section 4 template.

### 3.1 Abstract Skill Output (03-abstract)

---

### Status
`COMPLETE`

### Audit Findings & Evidence Check

- **Word Count:** 147 words (target: 50–150 words; `venue_word_limit`: 150, unstructured single-paragraph prose)
- **BPMRC Completeness Summary:** B: `PASS` | P: `PASS` | M: `PASS` | R: `PASS` | C: `PASS`

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| A1 | Abstract vs. Summary | `PASS` | Delivers concrete empirical outcomes (`93%`/`25%`, offline hindsight budget outcomes with `0.0025` deficit, routing latencies, and `5%` noise impact) with zero teaser wording. |
| A2 | Word Count Discipline | `PASS` | 147 whitespace-delimited words, strictly within 50–150 words with 3-word headroom below the 150-word venue ceiling. |
| A3 | Self-Contained Rule | `PASS` | Zero external citations, zero figure/table/section references, and zero undefined acronyms (`large language models (LLMs)` defined on first use; units `seconds` and `percentage points` written in full; only proper names `ChatArena`, `RouterBench`, `GPT-4`, `Instructor-XL`, and `text-embedding-3-small` appear without expansion; method acronyms such as `PILOT`, `CMAB`, `LinUCB`, `ON-MCKP`, `ZCL`, `OFUL`, and `MMLU` are avoided). |
| A4 | BPMRC Structural Completeness | `PASS` | All 5 BPMRC elements are present in order within a single unstructured paragraph appropriate for `research_stage = completed_empirical`. |
| A5 | Verb Tense & Signal Words | `PASS` | B uses present simple (`balances`, `lacks`, `require`) with contrast signal `yet`; P uses present simple (`This study investigates whether...`); M uses past simple (`Using offline simulation, we pretrained... initialized... enforced`); R uses past simple (`achieved`, `exceeded`, `averaged`, `lowered`); C uses present/tentative modal (`These findings suggest... may lower... pending...`). Zero future `"will"` or tense drift. |
| A6 | Factual Results vs. Tentative Conclusion | `PASS` | Past-tense objective metrics—including the `$1.00` deficit (`0.0025`) and `5%` noise degradation—are strictly separated from hedged, scope-bounded implications (`suggest`, `may lower`, offline single-turn scope, and deferred budget-integrated learning and live validation). |
| A7 | Body-to-Abstract Reconciliation | `PASS` | 100% of numbers, sample sizes, model/dataset names, units, directional claims, and absolute (pp) vs. relative (%) drops match `evidence-brief.md` verbatim. Discrepancies logged in Sec. 6 are properly avoided (raw Table 2 latencies used without swapped prose multipliers; Table 5 absolute `−3.1` pp and relative `−4.07%` distinguished; Table 1 `$1.50` printed-vs-raw rounding difference avoided by omitting the cell diff). No unsupported `"significantly"` claim appears (headline multi-LLM curves lack p-values). |

#### Body-to-Abstract Claim & Metric Reconciliation
| Abstract Claim / Number | Source in Input / Body Text | Match Status (`VERIFIED` / `MISMATCH` / `MISSING_SOURCE`) | Notes |
| :--- | :--- | :--- | :--- |
| `Deploying large language models (LLMs) balances quality against costs` | `evidence-brief.md` Sec. 2.1 ("balancing response quality against heterogeneous proprietary API pricing and open-source inference costs") | `VERIFIED` | Compressed background wording; preserves core trade-off. |
| `static compression lacks per-query adaptability and supervised routers require exhaustive labels` | `evidence-brief.md` Sec. 2.2 ("cannot adapt per query at inference time"; "require exhaustive all-LLM inference on every training query to obtain optimal routing labels") | `VERIFIED` | Prior fixed-trade-off bandit routing omitted from B for 150-word headroom. |
| `preference-prior-informed contextual bandit with online knapsack budgeting ... under partial feedback and budgets` | `evidence-brief.md` Sec. 2.3 (RQ1–RQ2), Sec. 3.2–3.3 | `VERIFIED` | Avoids undefined acronyms (`PILOT`, `CMAB`, `ON-MCKP`). |
| `offline simulation` | `evidence-brief.md` Sec. 3.1 ("offline benchmark simulation"), Sec. 5 | `VERIFIED` | Reflects Tier 1 generalizability boundary. |
| `pretrained embeddings on filtered ChatArena human-preference pairs` | `evidence-brief.md` Sec. 3.3 item 1 (two-phase pretraining of query projection and LLM embeddings on filtered ChatArena pairwise comparisons) | `VERIFIED` | Faithful high-level summary of Phases 1–2. |
| `initialized ridge-regression parameters from inverse-accuracy-weighted priors` | `evidence-brief.md` Sec. 3.3 item 2 (`A_a^0 = λ_a · I`, `b_a^0 = λ_a · θ_a^{pref}`, `λ_a` = inverse pretraining accuracy) | `VERIFIED` | Avoids undefined acronym `LinUCB`. |
| `enforced deployment budgets via a binned threshold policy` | `evidence-brief.md` Sec. 3.3 item 3 (finite-horizon binned ZCL threshold policy with spillover) & Sec. 5 ("enforced only during deployment") | `VERIFIED` | Avoids undefined acronym `ZCL`. |
| `RouterBench (36,497 samples, 64 tasks, 11 LLMs)` | `evidence-brief.md` Sec. 3.4 (`RouterBench`: `36,497` samples, `64` tasks, `k = 11`: 6 open-source, 5 proprietary) | `VERIFIED` | Exact counts. |
| `93% of GPT-4 performance at 25% of its cost, surpassing bandit baselines` | `evidence-brief.md` Sec. 4.1 / Fig. 3b ("`93%` of GPT-4's performance at `25%` of GPT-4's cost, consistently outperforming all contextual bandit baselines") | `VERIFIED` | No `"significantly"` wording used (no p-values reported for headline curves per Sec. 5). |
| `exceeded offline hindsight at $0.25, $0.50, and $1.50 (0.0025 deficit at $1.00)` | `evidence-brief.md` Sec. 4.2, Table 1 (`$0.25`: `0.6557` vs `0.6079`; `$0.50`: `0.6840` vs `0.6602`; `$1.00`: `0.7240` vs `0.7265`, `−0.0025`; `$1.50`: `0.7814` vs `0.7740`) | `VERIFIED` | Separated into its own sentence so Table 1 is not over-attributed to `RouterBench`; avoids Sec. 6 `$1.50` rounding note (`+0.0073` printed vs `+0.0074` raw) by not stating that diff. |
| `Single-task routing averaged 0.065 (Instructor-XL) and 0.239 seconds (text-embedding-3-small) versus 2.5 for GPT-4` | `evidence-brief.md` Sec. 4.3, Table 2 (`MMLU`: `Instructor-XL` `0.065 s`, OpenAI `text-embedding-3-small` `0.239 s`, GPT-4 inference `2.5 s`) | `VERIFIED` | Follows Table 2 raw values; avoids Sec. 5.3 swapped `"10x and 38x"` prose per Sec. 6 Discrepancy 1; avoids undefined acronym `MMLU`. |
| `5% binary feedback noise lowered reward from 0.761 to 0.730 (−3.1 percentage points, −4.07% relative)` | `evidence-brief.md` Sec. 4.5, Table 5 (`MMLU`, `$1` budget: `0%` = `0.761`, `5%` = `0.730`, `−0.031` / `−3.1` pp, `−4.07%` relative) | `VERIFIED` | Explicitly separates absolute (pp) from relative (%) drop per A7 and Sec. 6 Discrepancy 2 (avoids `"less than 4%"` prose). |
| `suggest such routing may lower offline single-turn costs, pending budget-integrated learning and live validation` | `evidence-brief.md` Sec. 3.1 (Tier 1 offline simulation), Sec. 5 (decoupled deployment-only budget enforcement, single-turn evaluation only, live production validation deferred) | `VERIFIED` | Tentative modal + present tense; captures all three core scope boundaries. |

### Missing Information Requests
None.

### Proposed / Revised Text
Deploying large language models (LLMs) balances quality against costs, yet static compression lacks per-query adaptability and supervised routers require exhaustive labels. This study investigates whether a preference-prior-informed contextual bandit with online knapsack budgeting outperforms bandit baselines under partial feedback and budgets. Using offline simulation, we pretrained embeddings on filtered ChatArena human-preference pairs, initialized ridge-regression parameters from inverse-accuracy-weighted priors, and enforced deployment budgets via a binned threshold policy. On RouterBench (36,497 samples, 64 tasks, 11 LLMs), the bandit achieved 93% of GPT-4 performance at 25% of its cost, surpassing bandit baselines. It exceeded offline hindsight at $0.25, $0.50, and $1.50 (0.0025 deficit at $1.00). Single-task routing averaged 0.065 (Instructor-XL) and 0.239 seconds (text-embedding-3-small) versus 2.5 for GPT-4; 5% binary feedback noise lowered reward from 0.761 to 0.730 (−3.1 percentage points, −4.07% relative). These findings suggest such routing may lower offline single-turn costs, pending budget-integrated learning and live validation.

---

### 3.2 Title Skill Output (01-title)

---

### Status
`COMPLETE`

### Audit Findings & Evidence Check

- **Detected Study Design Tier:** Tier 1 — Controlled empirical benchmark experiment paired with theoretical regret analysis (`PI-OFUL` bound), bounded strictly to offline single-turn benchmark simulation rather than live production traffic.
- **Alignment Confidence:** `VERIFIED` (full body evidence and quantitative findings supplied via `evidence-brief.md` and `approved_abstract_text`)
- **A/B/C/D Decomposition (from provided input):**
  - **A (Product / Object):** Single-turn large language model (LLM) routing across a heterogeneous pool of `11` LLMs (`6` open-source, `5` proprietary).
  - **B (Objective / Purpose):** Balancing response quality against user-specified cumulative cost budgets `B` under partial bandit feedback (with low routing latency overhead and bounded cumulative regret), plus assessing sensitivity to embedders, feedback noise, `alpha`, and query complexity.
  - **C (Method / Key Attribute):** Two-phase offline pretraining on filtered `ChatArena` human-preference pairs, online ridge-regression contextual bandit initialization weighted by inverse pretraining accuracy (with `PI-OFUL` regret analysis), and a finite-horizon binned ZCL threshold online multi-choice knapsack cost policy with unused-budget spillover.
  - **D (Context / Scope):** Offline single-turn benchmark simulation on `RouterBench` (`36,497` samples, `64` tasks) using `text-embedding-3-small` and `Instructor-XL` query embedders (`MMLU` single-task subsets for latency and feedback-noise checks; filtered `ChatArena` subset for pretraining and `500`-sample offline preference evaluation).
- **Proposed Title (if supplied):** None supplied (pure drafting mode; `"Adaptive LLM Routing Under Budget Constraints"` excluded from verbatim reuse).

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| T1 | Abstract-of-the-Abstract Signal | `PASS` | All three drafted candidates place high-value terms (`LLM Routing`, `Contextual Bandits`, `Cost Budgets`/`Budgeting`, `Offline`) early and convey topic, objective, and evaluation setting clearly. |
| T2 | A/B/C/D Coverage | `PASS` | Candidate 1 covers A, B, C, and D explicitly (including `Single-Turn` and `RouterBench`); Candidates 2 and 3 preserve A/B/C/D while prioritizing conciseness (Candidate 2) or theoretical/algorithmic framing (Candidate 3). |
| T3 | Redundant Openers | `PASS` | Zero filler lead-in phrases (`A Study of`, `An Investigation into`, `Research on`, `Towards`, etc.) across all three candidates. |
| T4 | Promotional / Hype Language | `PASS` | Neutral academic tone throughout; zero hype or promotional modifiers (`novel`, `dramatic`, `superior`, `optimal`, `breakthrough`, `cutting-edge`, etc.). |
| T5 | Jargon, Acronyms & Noun Stacks | `PASS` | Only the standard, widely recognized acronym `LLM` is used. Niche acronyms (`PILOT`, `ON-MCKP`, `LinUCB`, `PI-OFUL`, `ZCL`) are excluded and translated into descriptive terminology. Zero ambiguous 4+ unpunctuated noun stacks (maximum modifier chains are 2–3 terms separated by prepositions or colons). |
| T6 | Evidence-to-Claim Alignment | `PASS` | Pure drafting mode (no proposed title failing `T6`). All three candidates frame the contribution neutrally and bound scope explicitly to offline evaluation/simulation without asserting live-production savings, multi-turn generalization, universal superiority, or unstated causal effects. |
| T7 | PRISMA Systematic Review Label | `N/A` | `is_systematic_review` is `false`; the study is a controlled empirical benchmark experiment with theoretical regret analysis, not a systematic review. |
| T8 | Conciseness, Subtitle & Limit Compliance | `PASS` | Candidates contain 14, 11, and 15 whitespace-delimited words respectively (16, 13, and 16 if splitting hyphens), all within `venue_word_limit` (`16` / `10–16` guideline). Colons in Candidates 1 and 3 strictly follow clean `Topic: Context` / `Method: Theory and Context` formatting; Candidate 2 omits a colon. No duplicated stems or fluff subtitles. |

**Evidence-Alignment Explanation:**
No `proposed_title` was supplied, so no `EVIDENCE_MISMATCH` occurs. Although the underlying study design sits in Tier 1 (controlled empirical benchmark experiment with theoretical regret analysis), the supplied body evidence restricts generalizability in three concrete ways: (1) all evaluations are offline single-turn benchmark simulations (`RouterBench` and filtered `ChatArena`, with output token counts estimated from tuning-partition means) rather than live production traffic or multi-turn conversations; (2) budget enforcement is decoupled from Algorithm 1's online bandit learning phase (Sec. 7); and (3) headline multi-LLM routing curves lack formal statistical significance tests (only Table 4 reports Mann-Whitney U p-values), deployment lagged offline hindsight at `$1.00` by `0.0025`, and `5%` binary feedback noise reduced `MMLU` reward from `0.761` to `0.730` (`−3.1` pp / `−4.07%` relative). Accordingly, all three drafted candidates use neutral descriptive and methodological framing explicitly anchored to offline simulation/evaluation, avoid causal superiority verbs (`outperforms`, `improves`, `reduces`, `proves`), omit unstated performance metrics, and exclude the withheld published title verbatim.

### Missing Information Requests
- None.

### Proposed / Revised Text
1. **Recommended Title (Balanced A/B/C/D):** "Single-Turn LLM Routing via Preference-Prior Contextual Bandits and Online Knapsack Budgeting: Offline RouterBench Simulation" (14 words)
   - *Trimming & alignment note:* Removes niche acronyms (`PILOT`, `ON-MCKP`, `LinUCB`, `ZCL`), avoids duplicate budget stems, keeps high-value terms (`Single-Turn LLM Routing`) first, uses the colon strictly for `Topic: Context`, and explicitly bounds scope to `Single-Turn` and `Offline RouterBench Simulation` (14 whitespace words; 16 hyphen-split).
2. **Concise Alternative:** "Offline Single-Turn LLM Routing Under Cost Budgets via Preference-Prior Contextual Bandits" (11 words)
   - *Trimming & alignment note:* Drops the colon, `Online Knapsack Budgeting`, and dataset name `RouterBench` to tighten length to 11 words (13 hyphen-split) while preserving `Offline Single-Turn`, `Under Cost Budgets`, and `Preference-Prior Contextual Bandits` so Tier 1 scope stays strictly bounded.
3. **Method-Foregrounded Alternative:** "Preference-Informed Contextual Bandits with Binned Knapsack Thresholding for LLM Routing: Regret Analysis and Offline Simulation" (15 words)
   - *Trimming & alignment note:* Foregrounds core C elements (preference-prior initialization, finite-horizon binned ZCL threshold knapsack policy, and Proposition 2.1 regret analysis) without internal codenames (`PILOT`, `PI-OFUL`, `ON-MCKP`, `ZCL`); trims `Single-Turn` and `RouterBench` to remain within the 16-word cap (15 whitespace words; 16 hyphen-split) while retaining `Offline Simulation` to prevent live-production overgeneralization.

---

### 3.3 Keywords Skill Output (02-keywords)

---

### Status
`COMPLETE`

### Audit Findings & Evidence Check

- **Target Count Range:** `5–7` (venue: `ACL / EMNLP (US English)`; controlled vocabulary: `None` — final terms are explicitly labeled as **suggested indexing terms**, with zero fabricated ACM CCS, IEEE, or MeSH codes/IDs)
- **Title Provided:** `"Single-Turn LLM Routing via Preference-Prior Contextual Bandits and Online Knapsack Budgeting: Offline RouterBench Simulation"`
- **Concept Coverage Check (from `source_text`):**
  - **Problem / Phenomenon:** quality-vs.-cost trade-off under deployment budgets, partial feedback, per-query model selection, static compression lacking per-query adaptability, exhaustive labeling burden of supervised routers, binary feedback noise (`5%` noise lowering reward from `0.761` to `0.730`).
  - **Domain / Context:** large language models (LLMs; 11-model pool), single-turn query routing, human preference data (filtered `ChatArena` pairs), offline benchmark simulation (`RouterBench`: `36,497` samples, `64` tasks).
  - **Method / Technique:** two-phase preference-prior pretraining (cosine-distance triplet loss, binary cross-entropy), contextual bandits (`LinUCB`, online ridge regression initialized with inverse-accuracy-weighted priors, `Epoch-Greedy`), theoretical regret analysis (`PI-OFUL` cumulative regret bound), online multi-choice knapsack (`ON-MCKP` / ZCL threshold algorithm with finite-horizon binning and spillover), query embeddings (`text-embedding-3-small`, `Instructor-XL`), baselines (`HybridLLM`, `RouteLLM`).

#### Item-by-Item Keyword Audit Table
<!-- `initial_keywords` omitted; auditing the extracted candidate pool (36 terms) including Future-Work, umbrella, internal, synonym, title-overlap, and cap-constrained candidates. -->

| # | Candidate Term | Category (Problem / Domain / Method / Off-Topic) | Decision (`Keep` / `Merge` / `Remove`) | Triggered Rule(s) | Exact Reason & Evidence / Canonical Form |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `Large Language Models` | Domain | `Keep` | `K1, K2, K4, K5` | Canonical 3-word full form of `LLM`; grounded in Abstract (`"Deploying large language models (LLMs)"`) and Sec. 3.2 (`"pool of k black-box LLMs"`). Minor acronym relationship with title token `LLM` retained as essential domain anchor expanding the abbreviation for full-phrase discoverability. |
| 2 | `Human Preferences` | Domain | `Keep` | `K1, K2, K4, K5` | Canonical 2-word plural form grounded in Abstract (`"filtered ChatArena human-preference pairs"`) and Sec. 3.3 (`"ChatArena human preference data"`). Minor stem overlap (`Preference` vs. title `Preference-Prior`), while adding `Human`, which is absent from the title. |
| 3 | `Partial Feedback` | Problem | `Keep` | `K1, K2, K5` | Exact 2-word phrase in Abstract (`"under partial feedback and budgets"`). Zero verbatim, acronym, or stem overlap with `paper_title`; captures the core partial-information problem setting. |
| 4 | `Model Selection` | Problem | `Keep` | `K1, K2, K5` | Standard 2-word ML/NLP problem term directly grounded in Sec. 3.2 (`"at each step t the router selects a single LLM l"`). Zero verbatim, acronym, or stem overlap with `paper_title`. |
| 5 | `LinUCB` | Method | `Keep` | `K1, K2, K4, K5` | Established 1-word contextual bandit algorithm name grounded in Sec. 3.3 (`"Extends LinUCB via online ridge regression"`) and Sec. 3.4 baselines. Zero title overlap; retained verbatim as source text provides no acronym expansion (none fabricated). |
| 6 | `Ridge Regression` | Method | `Keep` | `K1, K2, K4, K5` | Exact 2-word statistical method grounded in Abstract (`"initialized ridge-regression parameters"`) and Sec. 3.3 (`"online ridge regression"`). Distinct scientific dimension from `LinUCB` (parameter estimator vs. bandit algorithm); zero title overlap. |
| 7 | `Regret Analysis` | Method | `Keep` | `K1, K2, K5` | Standard 2-word theoretical evaluation term grounded in Sec. 3.1 (`"theoretical regret analysis"`) and Sec. 3.3 (`"smaller cumulative regret bound"`). Zero title overlap. |
| 8 | `LLM` / `LLMs` | Domain | `Merge` | `K3, K4` | Acronym and plural variants of canonical **`Large Language Models`** (#1) (Abstract: `"large language models (LLMs)"`). Merged to eliminate duplicate concept clustering. |
| 9 | `ChatArena Human Preference Data` | Domain | `Merge` | `K2, K3` | Overly specific 5-word dataset-qualified phrase (Sec. 3.3: `"ChatArena human preference data"`). Merged into concise, searchable **`Human Preferences`** (#2). |
| 10 | `Human-Preference Pairs` | Domain | `Merge` | `K3, K4` | Hyphenated variant from Abstract (`"human-preference pairs"`). Merged into canonical **`Human Preferences`** (#2). |
| 11 | `Bandit Feedback` | Problem | `Merge` | `K3, K5` | Near-duplicate feedback-regime term (`evidence-brief.md` Sec. 2.3: `"partial bandit feedback"`, `"noisy bandit feedback"`). Merged into **`Partial Feedback`** (#3), avoiding stem overlap with title token `Bandits`. |
| 12 | `Online Ridge Regression` | Method | `Merge` | `K3, K5` | Grounded in Sec. 3.3 (`"online ridge regression"`), but redundantly repeats title token `Online`. Merged into canonical **`Ridge Regression`** (#6). |
| 13 | `Cumulative Regret Bound` | Method | `Merge` | `K2, K3` | Narrower theoretical artifact (Sec. 3.3: `"cumulative regret bound"`). Merged into broader canonical **`Regret Analysis`** (#7). |
| 14 | `Theoretical Regret Analysis` | Method | `Merge` | `K2, K3` | Trim redundant modifier `"Theoretical"` (Sec. 3.1: `"theoretical regret analysis"`). Merged into concise 2-word **`Regret Analysis`** (#7). |
| 15 | `ON-MCKP` | Method | `Merge` | `K3, K4` | Paper-specific acronym (Sec. 3.3: `"Online Multi-Choice Knapsack Problem (ON-MCKP)"`). Collapsed into its full-form candidate **`Online Multi-Choice Knapsack`** (#31) per `K3/K4` (note: #31 itself is subsequently removed under `K5/K6`). |
| 16 | `Multi-Turn Conversational Routing` | Off-Topic | `Remove` | `K1` | **Future work only** (`evidence-brief.md` Sec. 5: `"Empirical experiments evaluate single-turn queries only; multi-turn conversational routing is deferred to future work."`). Including it misrepresents completed scope. |
| 17 | `Budget-Constrained Online Learning` | Off-Topic | `Remove` | `K1` | **Future work only** (`evidence-brief.md` Sec. 5: `"integrating budget-constrained online learning is explicitly deferred to future work."`). Budget enforcement is decoupled from online learning here. |
| 18 | `Artificial Intelligence` | Off-Topic | `Remove` | `K1, K2` | Ungrounded buzzword absent from Abstract and Sec. 3; also overly broad umbrella term matching unrelated subfields. |
| 19 | `Models` | Off-Topic | `Remove` | `K2` | Overly broad umbrella word matching millions of unrelated papers; covered specifically by **`Large Language Models`** (#1). |
| 20 | `Data` | Off-Topic | `Remove` | `K2` | Overly broad umbrella word with minimal indexing precision. |
| 21 | `Algorithm` | Off-Topic | `Remove` | `K2` | Overly broad umbrella word; replaced by specific method terms **`LinUCB`** (#5) and **`Ridge Regression`** (#6). |
| 22 | `System` | Off-Topic | `Remove` | `K2` | Overly broad umbrella word; uninformative for scholarly discoverability. |
| 23 | `PILOT` | Method | `Remove` | `K2, K4` | Internal paper acronym (`"Preference-prior Informed LinUCB fOr Adaptive RouTing"`, Sec. 3.3); low external searchability before broad adoption. |
| 24 | `PI-OFUL` | Method | `Remove` | `K2, K4` | Internal proof-analysis acronym (Sec. 3.3, Prop. 2.1); obscure as a standalone search tag. Theoretical contribution is indexed by **`Regret Analysis`** (#7). |
| 25 | `Inverse-Accuracy-Weighted Priors` | Method | `Remove` | `K2` | Overly narrow, implementation-specific phrase (Abstract: `"inverse-accuracy-weighted priors"`); non-standard scholarly search query. |
| 26 | `ZCL Threshold Algorithm` | Method | `Remove` | `K2, K4` | Narrow phrase containing unexplained acronym `ZCL` (Sec. 3.3: `"ZCL threshold algorithm"`); source text provides no expansion. |
| 27 | `LLM Routing` | Domain | `Remove` | `K5` | Verbatim match in `paper_title` (`"...LLM Routing..."`); redundant for indexing alongside the title. |
| 28 | `Contextual Bandits` | Method | `Remove` | `K5` | Verbatim match in `paper_title` (`"...Contextual Bandits..."`); complementary method coverage provided by **`LinUCB`** (#5), **`Ridge Regression`** (#6), and **`Regret Analysis`** (#7). |
| 29 | `Single-Turn` | Domain | `Remove` | `K5` | Verbatim match in `paper_title` (`"Single-Turn..."`); redundant with title. |
| 30 | `Offline RouterBench Simulation` | Method | `Remove` | `K2, K5` | Verbatim match in `paper_title` (`"...Offline RouterBench Simulation"`); bundles evaluation mode, benchmark name, and design into one redundant phrase. |
| 31 | `Online Multi-Choice Knapsack` | Method | `Remove` | `K5, K6` | Canonical full form absorbing `ON-MCKP` (#15) (Sec. 3.3: `"Online Multi-Choice Knapsack Problem"`), but duplicates two tokens (`Online`, `Knapsack`) of title phrase `"Online Knapsack Budgeting"`; pruned to optimize title complementarity and honor the `5–7` cap. |
| 32 | `Query Embeddings` | Method | `Remove` | `K6` | Valid grounded 2-word candidate (Sec. 3.3: `"query and LLM embeddings"`, Sec. 3.4: `"Query Embedders"`), zero title overlap, but lower-level representation component than #5–#7; excluded to stay within the `5–7` target. |
| 33 | `Triplet Loss` | Method | `Remove` | `K6` | Valid grounded 2-word candidate (Sec. 3.3: `"cosine-distance triplet loss"`), zero title overlap, but limited to Phase 1 pretraining; excluded to preserve balanced Problem/Domain/Method coverage within `5–7` terms. |
| 34 | `Threshold Policy` | Method | `Remove` | `K6` | Valid grounded 2-word candidate (Abstract: `"binned threshold policy"`), zero title overlap, but less distinctive for indexing than #5–#7; excluded to stay within `5–7` terms. |
| 35 | `Feedback Noise` | Problem | `Remove` | `K6` | Valid grounded 2-word candidate (Abstract: `"5% binary feedback noise"`), zero title overlap, but reflects a secondary robustness probe rather than the primary problem; excluded to prioritize **`Partial Feedback`** (#3) and **`Model Selection`** (#4). |
| 36 | `Budget Constraints` | Problem | `Remove` | `K5, K6` | Valid grounded 2-word candidate (Sec. 3.2: `"total budget constraint"`), shares root `budget` with title token `Budgeting`; excluded in favor of zero-overlap **`Partial Feedback`** (#3) and **`Model Selection`** (#4). |

**Summary Counts:** Initial: 36 | Kept: 7 | Merged: 8 | Removed: 21 | Newly Added (from text): 0 | Final Count: 7

**Complementarity & Normalization Notes:**
- **Controlled Vocabulary Status:** All 7 final terms are **suggested indexing terms**. No verified controlled vocabulary (`ACM CCS`, `IEEE Taxonomy`, or `MeSH`) was supplied, so no taxonomy codes or IDs are assigned or fabricated.
- **Spelling, Number & Acronym Normalization (`ACL / EMNLP — US English`):** All terms follow US English conventions and consistent Title Case (with canonical algorithm styling for `LinUCB`). Countable domain concepts use standard plural forms (`Large Language Models`, `Human Preferences`), while uncountable/abstract concepts stay singular (`Partial Feedback`, `Model Selection`, `Ridge Regression`, `Regret Analysis`). `LLM` is expanded to `Large Language Models`; paper-specific/unexplained acronyms (`PILOT`, `PI-OFUL`, `ON-MCKP`, `ZCL`) are excluded. `LinUCB` is retained as a standard contextual bandit algorithm name without fabricating an expansion absent from the supplied text.
- **Length & Bucket Balance (`K2, K6`):** Every final term is a concise **1–3 word** phrase (`3, 2, 2, 2, 1, 2, 2` words). Coverage is balanced across **Domain (2)**, **Problem (2)**, and **Method (3)** (`7` total, target `5–7`).
- **Title Complementarity (`K5`):** Checked against every title segment (`Single-Turn`, `LLM Routing`, `Preference-Prior`, `Contextual Bandits`, `Online Knapsack Budgeting`, `Offline`, `RouterBench`, `Simulation`). **Zero** final terms overlap any title phrase verbatim. Five of seven (`Partial Feedback`, `Model Selection`, `LinUCB`, `Ridge Regression`, `Regret Analysis`) have **zero** verbatim, acronym, or stem overlap. Two minor, justified overlaps remain: `Large Language Models` (expands acronym `LLM` inside `"LLM Routing"` as an unavoidable core domain anchor) and `Human Preferences` (shares stem `Preference` with `"Preference-Prior"` while contributing `Human`, absent from the title). Title concepts `Preference-Prior` and `Online Knapsack Budgeting` remain indexed directly via the title itself.

### Missing Information Requests
- None.

### Proposed / Revised Text
**Final Curated Keywords (7 terms — suggested indexing terms, target 5–7):**
1. `Large Language Models` — *(Domain; grounded in: Abstract `"Deploying large language models (LLMs)"` and Sec. 3.2 `"pool of k black-box LLMs"`)*
2. `Human Preferences` — *(Domain; grounded in: Abstract `"filtered ChatArena human-preference pairs"` and Sec. 3.3 `"ChatArena human preference data"`)*
3. `Partial Feedback` — *(Problem; grounded in: Abstract `"under partial feedback and budgets"`)*
4. `Model Selection` — *(Problem; grounded in: Sec. 3.2 `"at each step t the router selects a single LLM l"`)*
5. `LinUCB` — *(Method; grounded in: Sec. 3.3 `"Extends LinUCB via online ridge regression"` and Sec. 3.4 baselines)*
6. `Ridge Regression` — *(Method; grounded in: Abstract `"initialized ridge-regression parameters"` and Sec. 3.3 `"online ridge regression"`)*
7. `Regret Analysis` — *(Method; grounded in: Sec. 3.1 `"theoretical regret analysis"` and Sec. 3.3 `"smaller cumulative regret bound"`)*

**Comma-Separated (Copy-Paste Ready):**
Large Language Models, Human Preferences, Partial Feedback, Model Selection, LinUCB, Ridge Regression, Regret Analysis

---

## 4. Cross-Section Consistency & Integrity Verification

| Audit Dimension | `evidence-brief.md` | Abstract (`03-abstract`) | Title (`01-title`) | Keywords (`02-keywords`) | Result |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Exact Word / Item Counts** | Source base (Sec. 1–6) | `147` whitespace words (`50–150` limit) | `14` whitespace words / `16` hyphen-split (`<= 16` limit) | `7` terms (`5–7` target; `1–3` words each) | `PASS` |
| **Numerical Accuracy** | Table 1–6 & Sec. 4–5 values | `36,497`, `64`, `11`, `93%`/`25%`, `$0.25/$0.50/$1.50` vs. `$1.00` (`0.0025` deficit), `0.065`/`0.239`/`2.5 s`, `5%` noise `0.761 → 0.730` (`−3.1` pp, `−4.07%` rel.) | Zero unstated numbers | Zero numeric claims | `PASS` |
| **Acronym Self-Containment** | Full definitions/context | Only `LLMs` used; defined on first use (`large language models (LLMs)`); zero citations/table/fig/sec refs | Only widely recognized `LLM` used (`T5`); zero niche acronyms | `LLM` expanded; `LinUCB` retained as standard name (no fabricated expansion); paper codenames (`PILOT`, `PI-OFUL`, `ON-MCKP`, `ZCL`) excluded | `PASS` |
| **Claim-Strength Alignment** | Tier 1 offline simulation; no headline p-values | Past-tense results + tentative conclusion (`suggest`, `may lower`); zero unsupported `"significantly"` | Neutral framing bounded to `Single-Turn` and `Offline RouterBench Simulation`; zero hype/causal overclaims; published title not copied | Every term reflects completed work only; no superiority or volume claims | `PASS` |
| **Title–Keyword Complementarity** | N/A | Consistent vocabulary across all three | Primary indexing anchor | `0` verbatim title overlaps; `5/7` zero verbatim/acronym/stem overlap; `2/7` justified anchor/expansion overlaps | `PASS` |
| **Future-Work Exclusion** | Sec. 5 defers multi-turn & budget-integrated online learning | Explicitly labeled as pending (`pending budget-integrated learning and live validation`) | Bounded to `Single-Turn` and `Offline` | Both future-work topics explicitly audited and removed (`#16`, `#17`, rule `K1`) | `PASS` |
| **Source-Discrepancy Protection** | Sec. 6 flags Discrepancies 1 & 2 (+ Table 1 rounding note) | Uses Table 2 raw latencies (`0.065`, `0.239`); separates `−3.1` pp and `−4.07%` rel.; omits `$1.50` printed/raw diff | Zero swapped multipliers or noise claims | Zero discrepancy references | `PASS` |
| **PII, Secrets & Fabrication** | Emails, DOIs, URLs, original abstract excluded | Zero emails, DOIs, URLs, fabricated stats, or original abstract reuse | Zero emails, DOIs, URLs, or hype | Zero emails, DOIs, URLs, or fabricated ACM CCS / IEEE / MeSH codes | `PASS` |
