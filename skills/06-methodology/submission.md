# Submission Package: Methodology Alignment & Reproducibility Audit Skill (`06-methodology`) (`06-methodology`)

> Combined, standalone editable document generated from `skills/06-methodology/SKILL.md` and `skills/06-methodology/test-example.md` for course submission (Moodle upload).

---

## Part I — Agent Skill Specification (`SKILL.md`)

```yaml
name: 06-methodology
description: Audits alignment between research questions and research design and checks reproducibility across sampling/splitting, instruments/environment, execution protocol, analysis pipeline, and validity/ethics/PRISMA criteria, flagging every replication break without assuming defaults.
version: 1.2.0
```

# Methodology Alignment & Reproducibility Audit Skill (`06-methodology`)

## 1. Name & Goal

- **Skill Name:** Academic Methodology & Reproducibility Auditor (`06-methodology`)
- **Primary Goal:** Verify rigorous alignment between the stated **Research Question(s)** and **Research Design**, and structure or audit the full methodology section against a **5-dimension Reproducibility Checklist** (plus PRISMA search/selection protocol when applicable). Every omission, ambiguity, or missing parameter that would stop an independent researcher from faithfully replicating the study is flagged explicitly without silently assuming defaults.
- **Explicitly Out of Scope:**
  - Inventing default hyperparameters, train/test split ratios, random seeds, software versions, statistical tests, or sampling strategies.
  - Reporting or interpreting experimental results (use `07-results`).
  - Rewriting the paper's literature review (use `05-literature-review`) or conclusion (use `08-conclusion`).

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `research_questions` | **Required** | List[String] / String | Explicit research question(s), objectives, or testable hypotheses. |
| `research_design` | **Required** | String | Chosen empirical/computational design (e.g., controlled experiment, ablation, survey, mining study, case study, quasi-experiment, systematic review). |
| `draft_methodology` | **Required** | String | Draft methodology text or structured specification detailing population/data, instruments/tools, execution steps, analysis, and validity/ethics. |
| `is_systematic_review` | Optional | Boolean | When `true`, enables PRISMA search/selection reproducibility checks (databases, exact query strings, date limits, dual-reviewer screening, extraction form). |
| `domain_type` | Optional | Enum | `ml_ai`, `llm`, `multi_agent`, `software_engineering`, `human_subjects_hci`, `systems_benchmark`, `qualitative`, `theoretical`, `mixed_methods`, or `other` (activates only relevant conditional modules; never applies irrelevant criteria across paradigms). |

---

## 3. Writing & Evaluation Steps

### A. Structuring & Drafting Steps (Reproducibility Architecture)

1. **Map Each RQ to Design & Evidence:** Create an explicit traceability row linking every RQ to: (a) the design choice, (b) the measured variables/outcomes, and (c) the analysis method that directly answers it.
2. **Organize Methodology Into the 5 Reproducibility Subsections:**
   - **1. Population, Dataset & Sampling / Splitting Strategy:** Exact data/participant source, inclusion/exclusion criteria, sample size, **sampling method** (random, stratified, convenience, purposive, etc.), and train/validation/test or temporal splitting strategy (**including data-leakage prevention**, deduplication, or grouping by entity/time where relevant).
   - **2. Variables, Instruments & Hardware/Software Environment:** Independent/dependent/control variables, measurement instruments/questionnaires/sensors, exact model/library/framework/OS **versions**, and hardware specs (CPU/GPU/RAM).
   - **3. Step-by-Step Execution Protocol, Hyperparameters & Controls:** Chronological procedure enabling line-by-line replication, preprocessing rules, baselines, randomization/blinding/order counterbalancing, hyperparameter values, tuning budgets, random seeds, and number of repeated runs.
   - **4. Statistical or Computational Analysis Pipeline & Evaluation Metrics:** Exact metric formulas/definitions, aggregation rules, statistical tests, **assumptions checked** (normality, independence, homoscedasticity), multiple-comparison corrections, significance thresholds (`α`), effect-size metrics, and confidence intervals / uncertainty quantification.
   - **5. Validity, Reliability, Ethics & Bias Mitigation:** Internal/external/construct/conclusion validity threats and mitigations; inter-rater reliability (if human annotation); IRB/ethics approval, informed consent, privacy/anonymization, data-licensing, and conflict/bias controls. *(If `is_systematic_review = true`, include PRISMA search databases, exact verbatim search strings, screening protocol, conflict resolution, risk-of-bias tool, **extracted data items**, and **synthesis / meta-analysis eligibility & procedures**.)*
3. **Apply Conditional Design/Domain Modules (ONLY when matching `domain_type` / `research_design`; never cross-apply across paradigms):**
   - **ML/AI (`ml_ai`):** Group-aware/temporal splitting, leakage prevention, baseline fairness, ablations, seeds/uncertainty, and computational cost.
   - **LLM Research (`llm`):** Exact model IDs/versions and access dates, exact system/task prompt templates, decoding/sampling params (`temperature`, `top_p`), benchmark/prompt contamination checks, output parsing & invalid-output handling, LLM-as-a-judge bias & agreement, and distinguishing base-model vs. full-system evaluation.
   - **Multi-Agent Systems (`multi_agent`):** Agent roles/capabilities, communication topology, shared vs. private state, routing/conflict resolution, termination conditions, single-agent baseline, and **computational budget fairness** (verifying whether gains stem from coordination rather than more LLM calls, tokens, or agents).
   - **Qualitative & Theoretical (`qualitative`, `theoretical`):** For qualitative studies, check sampling, protocols, coding, reflexivity, triangulation, and trustworthiness. **NEVER** force quantitative statistical significance tests or experimental datasets onto qualitative or pure theoretical studies.
4. **Apply Methodological Voice & Tense Check:** Use **active voice / "we"** when describing the authors' own methodological decisions, design choices, and original procedures (avoiding ambiguous passive voice where agency matters). Use **Past Simple** for executed study procedures (*collected*, *split*, *trained*, *evaluated*) and **Present Simple** for established mathematical equations or standard definitions (*is defined as*, *denotes*).
5. **Gate Rule Before Rewriting:** Classify every absent detail as **(a) missing from draft**, **(b) genuinely unavailable** (e.g., closed proprietary API weights), or **(c) not applicable to design**. For threats to validity, strictly separate *mitigations actually performed* from *residual limitations* (never invent unperformed mitigations). Only produce polished prose for complete sections—insert **no invented defaults**.

### B. Auditing & Verification Rules (Checklist)

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `M1` | **RQ ↔ Research Design Alignment** | Every RQ maps directly to an appropriate design, variable set, and analysis method capable of answering it. | Mismatch (e.g., causal RQ paired with cross-sectional survey, or RQ with no corresponding metric/analysis) → **`EVIDENCE_MISMATCH`** or **`NEEDS_MORE_INFO`**. |
| `M2` | **Population, Dataset & Sampling / Splitting** | Source, eligibility, exact `N`, sampling procedure, and split/leakage controls are fully specified. | Missing sampling method, missing split ratio/method, unstated deduplication/leakage guard, or unexplained exclusions → **REPLICATION BREAK (`FAIL`)**. |
| `M3` | **Variables, Instruments & Environment Versions** | Variables, tools, datasets, libraries, software versions, and hardware specs are concretely named. | Vague labels (*"standard Python libraries"*, *"a GPU"*, *"a survey"*) with missing versions/specs → **`FAIL`** or **`WARN`**. |
| `M4` | **Execution Protocol, Hyperparameters, Voice & Tense** | Ordered steps, preprocessing, baselines, hyperparameters, seeds, repetitions, and controls are fully reproducible; active voice (`"we"`) marks author decisions, Past Simple for executed procedures, Present Simple for standard definitions/equations. | Missing tuning procedure, missing baseline parity, missing seeds/repeats, vague phrasing (*"we tuned until good"*), or ambiguous passive voice/tense drift → **`FAIL`** (or **`WARN`** if style-only). |
| `M5` | **Analysis Pipeline & Evaluation Metrics** | Metric definitions, statistical tests, assumptions, corrections, `α`, effect sizes, and uncertainty measures are specified. | Missing statistical test, undefined metric variant (e.g., micro vs. macro F1), missing multiple-testing control, or omitted uncertainty reporting → **REPLICATION BREAK (`FAIL`)**. |
| `M6` | **Validity, Reliability, Ethics & Bias (or PRISMA)** | Threats, reliability metrics, ethics/consent/licensing (and if review: PRISMA search strings, screening protocol, **extracted data items**, and **synthesis / meta-analysis eligibility & procedures**) are explicitly addressed. | Human-subjects study missing ethics/consent, annotation study missing agreement metric, or review missing search strings/screening, extracted data items, or synthesis/meta-analysis procedures → **`FAIL`** / **`WARN`**. |
| `M7` | **Independent Replication Test** | An independent researcher can execute the identical study from the text alone without guessing parameters. | Any critical ambiguity requiring unstated assumptions → **`NEEDS_MORE_INFO`**. |

**Status Determination Rule:**
- Return **`EVIDENCE_MISMATCH`** if the stated `research_design` fundamentally cannot answer the stated `research_questions` (e.g., claiming causal testing with a purely observational design) or contradicts internal statements in `draft_methodology`.
- Return **`NEEDS_MORE_INFO`** if **any** critical reproducibility element (sampling/splitting method, core execution step, analysis/statistical test, metric definition, or PRISMA search/screening protocol) is missing or ambiguous.
- Return **`COMPLETE`** only when RQ ↔ Design alignment passes and an independent researcher could replicate the study without assuming any unstated default.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference (or minor voice preference) to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `draft_methodology` already satisfies `M1–M7` for its design/domain, recommend preserving it unchanged (`No revision required`). Never force quantitative benchmarks onto qualitative/theoretical designs or treat genuinely unavailable closed-model weights as author omissions; distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

#### RQ ↔ Research Design Alignment Matrix
| RQ ID | Research Question | Stated Design & Variables | Linked Analysis / Metric | Alignment (`ALIGNED` / `PARTIAL` / `MISMATCH`) | Exact Finding |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RQ1 | ... | ... | ... | ... | ... |

#### Reproducibility Checklist Audit
| Check ID | Reproducibility Dimension | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Severity (`BLOCKER` / `MAJOR` / `MINOR` / `NONE`) | Exact Replication Break / Evidence Basis |
| :--- | :--- | :--- | :--- | :--- |
| M1 | RQ ↔ Research Design Alignment | ... | ... | ... |
| M2 | Population, Dataset & Sampling / Splitting | ... | ... | ... |
| M3 | Variables, Instruments & Environment Versions | ... | ... | ... |
| M4 | Execution Protocol, Hyperparameters, Voice & Tense | ... | ... | ... |
| M5 | Analysis Pipeline & Evaluation Metrics | ... | ... | ... |
| M6 | Validity, Reliability, Ethics & Bias (or PRISMA) | ... | ... | ... |
| M7 | Independent Replication Test | ... | ... | ... |

### Missing Information Requests
<!-- Numbered, targeted, concrete questions addressing EVERY BLOCKER/MAJOR replication break. Never assume defaults. -->
1. **[Dimension / Check ID]:** <Targeted question stating exactly what parameter, procedure, version, or decision is missing and why replication fails without it.>

### Proposed / Revised Text
<!-- STRICT RULE: If Status is NEEDS_MORE_INFO or EVIDENCE_MISMATCH, DO NOT fill gaps with assumed defaults (e.g., 80/20 split, p < 0.05, random seed 42, Adam lr=1e-4). Present either a hold notice or a clearly bounded structural outline containing ONLY facts present in the input and explicit `[USER_INPUT_REQUIRED: ...]` markers — never invented values. -->
<Approved polished methodology text (if COMPLETE) OR explicit replication-hold notice + verified-facts-only outline.>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **HARD STOP — Zero Assumed Defaults:** Never silently insert standard defaults such as *"an 80/20 train-test split"*, *"stratified random sampling"*, *"5-fold cross-validation"*, *"p < 0.05"*, *"random seed 42"*, *"Adam optimizer"*, *"Cohen's κ > 0.8"*, or *"IRB approval was obtained."* If the author did not state it, mark it missing.
2. **Pinpoint Exact Replication Breaks:** Identify the exact sentence or omitted step where an independent researcher would be forced to guess, and explain the methodological consequence (e.g., data leakage, selection bias, unrepeatable p-value, unverifiable metric).
3. **Never Fabricate PRISMA Elements:** For systematic reviews, never invent database names, search query strings, date cutoffs, or screening counts.
4. **Never Soften RQ ↔ Design Mismatches:** If an observational protocol is framed as testing a causal hypothesis, flag `M1` as `MISMATCH` (`EVIDENCE_MISMATCH`) explicitly.
5. **Mandatory Clarifying Questions (tailor precisely to every omitted item):**
   - *"How were participants, repositories, or data records selected (exact sampling method, eligibility criteria, exclusions, and final N)?"*
   - *"How was the dataset split into train/validation/test or temporal folds, and what concrete steps prevented data leakage (e.g., deduplication, author/project/time grouping)?"*
   - *"Which exact software/library versions, hardware specifications, measurement instruments, and preprocessing parameters were used?"*
   - *"What were the exact execution steps, baseline configurations, hyperparameters, tuning budget, random seeds, and number of repeated runs?"*
   - *"Which statistical test or computational comparison pipeline, assumption checks, multiple-comparison corrections, significance threshold, effect-size measure, and uncertainty intervals were used?"*
   - *"What validity threats, inter-rater reliability measures, ethics/consent procedures, or PRISMA search strings/screening protocols apply?"*

---

## Part II — Adversarial Test Run (`test-example.md`)

# Adversarial Test Example: Methodology Skill (`06-methodology`)

## 1. Sample Input

- **research_questions:**
  - RQ1: Does fine-tuned CodeBERT detect vulnerable C/C++ functions more accurately than a rule-based static analyzer on real-world open-source commits?
- **research_design:** controlled comparative benchmark experiment
- **draft_methodology:** "We used a public NVD-linked dataset containing 6,200 labeled C/C++ functions collected from open-source commits. Experiments ran on a single NVIDIA A100 GPU (40 GB) using Python 3.11 and PyTorch 2.2 with the `microsoft/codebert-base` checkpoint. We fine-tuned the model for 5 epochs with a learning rate of 2e-5 and batch size 16, and compared its classification performance against a rule-based static analyzer baseline using F1-score. We will report whether CodeBERT significantly outperforms the baseline."
- **is_systematic_review:** false
- **domain_type:** ml_ai

---

## 2. Real Skill Output

### Status
`NEEDS_MORE_INFO`

### Audit Findings & Evidence Check

#### RQ ↔ Research Design Alignment Matrix
| RQ ID | Research Question | Stated Design & Variables | Linked Analysis / Metric | Alignment (`ALIGNED` / `PARTIAL` / `MISMATCH`) | Exact Finding |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RQ1 | Does fine-tuned CodeBERT detect vulnerable C/C++ functions more accurately than a rule-based static analyzer on real-world open-source commits? | Controlled comparative benchmark experiment comparing fine-tuned `microsoft/codebert-base` against an unnamed rule-based static analyzer on 6,200 labeled C/C++ functions from a public NVD-linked dataset collected from open-source commits. | F1-score (variant unspecified) and an unspecified significance check ("whether CodeBERT significantly outperforms the baseline"). | `PARTIAL` | The controlled comparative benchmark design can in principle answer RQ1, but alignment is incomplete: (1) RQ1 asks whether detection is "more accurately" performed, while the draft names only an undefined "F1-score" without linking the metric choice to the claim; (2) the rule-based static analyzer baseline and the mapping from NVD-linked function-level labels to real-world commit-level evaluation are undefined; (3) "significantly outperforms" has no stated statistical test, hypothesis formulation, or threshold. |

#### Reproducibility Checklist Audit
| Check ID | Reproducibility Dimension | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Severity (`BLOCKER` / `MAJOR` / `MINOR` / `NONE`) | Exact Replication Break / Evidence Basis |
| :--- | :--- | :--- | :--- | :--- |
| M1 | RQ ↔ Research Design Alignment | `WARN` | `MAJOR` | The comparative benchmark design fits RQ1 conceptually, but RQ1's phrase *"more accurately"* is mapped only to an unspecified *"F1-score"*, the baseline *"rule-based static analyzer"* is unnamed, and *"significantly outperforms"* lacks an operational statistical comparison rule. |
| M2 | Population, Dataset & Sampling / Splitting | `FAIL` | `BLOCKER` | Draft states only *"a public NVD-linked dataset containing 6,200 labeled C/C++ functions collected from open-source commits."* Omitted: exact dataset name/version/citation/license, class balance (vulnerable vs. non-vulnerable counts), eligibility/exclusion criteria, sampling method, train/validation/test split ratios or cross-validation scheme, and **all data-leakage guards** (exact/near-duplicate removal, repository/project/commit/pre- vs. post-patch grouping, and temporal splitting). |
| M3 | Variables, Instruments & Environment Versions | `FAIL` | `MAJOR` | Draft specifies *"single NVIDIA A100 GPU (40 GB)"*, *"Python 3.11"*, *"PyTorch 2.2"*, and *"`microsoft/codebert-base` checkpoint"*. Omitted: patch versions (`3.11.x`, `2.2.x`), CUDA/cuDNN/OS versions, CPU/RAM specs, exact library versions for tokenization/training/evaluation/statistics, checkpoint revision hash, explicit variable definitions (independent, dependent, control, label encoding), and the **baseline instrument** (tool name, exact version, rule set/configuration, and runtime dependencies). |
| M4 | Execution Protocol, Hyperparameters, Voice & Tense | `FAIL` | `BLOCKER` | Draft states only *"fine-tuned the model for 5 epochs with a learning rate of 2e-5 and batch size 16."* Omitted: chronological preprocessing and tokenization pipeline (truncation/padding/max length for long C/C++ functions), optimizer and its parameters, loss function (and any class-imbalance handling), LR schedule/warmup, weight decay, dropout, gradient accumulation/clipping, precision mode, classification head architecture, checkpoint selection rule, tuning procedure/budget, baseline invocation/context parity (standalone functions vs. full repository/headers) and alert-to-label mapping, decision threshold, random seeds, and number of repeated runs. **Voice & tense check:** active voice (`"We used"`, `"We fine-tuned"`) properly marks author decisions, and Past Simple matches completed procedures; however, `"We will report..."` introduces **future-tense drift** inside a completed past-tense methodology description and should be revised to Past Simple (*"We evaluated..."* / *"We tested..."*) once executed. |
| M5 | Analysis Pipeline & Evaluation Metrics | `FAIL` | `BLOCKER` | Draft states only *"using F1-score. We will report whether CodeBERT significantly outperforms the baseline."* Omitted: exact F1-score definition (binary positive-class vs. macro/micro/weighted), positive-class label definition, probability-to-class thresholding protocol, aggregation rules across runs/folds/projects, handling of failed parses/timeouts/truncations, **statistical test name**, unit of analysis (function vs. commit vs. project vs. run), assumption checks (normality, independence, homoscedasticity), one- vs. two-sided test specification, significance threshold (`α`), multiple-comparison correction, effect-size metric, and confidence intervals / uncertainty quantification. |
| M6 | Validity, Reliability, Ethics & Bias (or PRISMA) | `FAIL` | `MAJOR` | PRISMA checks are **`N/A`** (`is_systematic_review = false`). For validity, reliability, and ethics in `ml_ai` vulnerability detection, the draft omits internal validity threats (leakage, NVD-linked label noise, tuning imbalance), external validity threats (project/language/commit generalizability), construct validity threats (function-level vs. inter-procedural static analysis, single-metric framing), conclusion validity threats (stochasticity, statistical power), label reliability verification/inter-rater agreement (or cited validation), dataset/repository licensing compliance, responsible dual-use/security considerations, and bias/conflict controls. |
| M7 | Independent Replication Test | `FAIL` | `BLOCKER` | An independent researcher cannot replicate the study from the draft alone without inventing critical parameters across M2–M6: dataset identity and splits, leakage prevention, static analyzer identity and configuration, preprocessing and optimizer settings, random seeds and run counts, F1 variant, and the statistical significance test. |

### Missing Information Requests
1. **[Population, Dataset & Sampling / M2]:** Which exact public NVD-linked dataset (name, version, URL/DOI, release date, and license) was used, and how were the 6,200 labeled C/C++ functions selected (exact sampling method, project/commit eligibility criteria, exclusions, date range, and vulnerable vs. non-vulnerable class distribution)? Replication fails without knowing the exact source corpus and inclusion boundaries.
2. **[Dataset Splitting & Leakage Prevention / M2]:** How were the 6,200 functions split into training, validation, and test sets (or cross-validation folds), and what concrete steps prevented data leakage (e.g., exact/near-duplicate deduplication, grouping by repository/project, keeping pre- and post-patch commits in the same split, or temporal splitting)? Without this, an independent researcher cannot reproduce the evaluation partitions or rule out severe inflated performance from code clones or same-commit/future-to-past leakage.
3. **[Baseline Instrument & Environment Versions / M3]:** Which exact rule-based static analyzer (tool name, exact version, release/build, configured rule set/CWE coverage, and runtime dependencies) was used as the baseline? Additionally, what were the exact patch versions of Python (`3.11.x`) and PyTorch (`2.2.x`), the CUDA/cuDNN and OS versions, CPU/RAM specifications, exact versions of all training/tokenization/evaluation/statistics libraries, and the exact revision hash of `microsoft/codebert-base`? Replication cannot proceed while the baseline tool and dependency stack remain unnamed/unversioned.
4. **[Variable Definitions / M3, M1]:** What are the explicit independent, dependent, and control variables, the binary vulnerability label definition (including how NVD-linked commit metadata maps to function-level labels), and the rationale linking *"F1-score"* to RQ1's phrase *"more accurately"*? Missing definitions create construct ambiguity between accuracy, F1, and real-world commit detection.
5. **[Execution Protocol, Preprocessing & Model Hyperparameters / M4]:** What were the chronological preprocessing steps (including tokenization settings, max sequence length, truncation/padding strategy for C/C++ functions exceeding the model context window, and handling of comments/whitespace/macros), classification head architecture, optimizer and its parameters, learning rate schedule/warmup, weight decay, dropout, loss function (and any class-imbalance handling), precision mode, gradient clipping/accumulation, decision threshold, and checkpoint selection rule (final epoch 5 vs. best validation checkpoint)? Also specify whether the listed hyperparameters (`5 epochs`, `lr = 2e-5`, `batch size = 16`) were fixed a priori or selected via tuning (and if tuned, the search space, tuning split, and budget). Omitting these prevents faithful re-execution of the fine-tuning run.
6. **[Baseline Configuration Parity, Seeds & Repeated Runs / M4]:** What exact command/configuration was passed to the static analyzer, what input context did it receive (isolated function snippets vs. full repository/commit with headers and build context), how were analyzer warnings mapped to binary function-level predictions, and how were parsing errors, timeouts, or unsupported constructs handled? Additionally, what exact random seeds, determinism settings, and number of repeated runs were used for CodeBERT fine-tuning? Without these controls, the comparison against the baseline and across stochastic runs is not reproducible.
7. **[Metric Definition & Statistical Analysis Pipeline / M5]:** Which exact F1-score variant (binary positive-class, macro, micro, or weighted) and positive-class definition were used, and were precision, recall, or threshold-free metrics also computed? Which statistical test, unit of analysis (function-level paired vs. commit/project-level vs. run-level), assumption checks (normality, independence, homoscedasticity), tail direction, significance threshold (`α`), multiple-comparison correction, effect-size metric, aggregation rule across runs/folds, and confidence intervals/uncertainty quantification were used to evaluate *"whether CodeBERT significantly outperforms the baseline"*? Without these, the significance claim is unrepeatable and unverifiable.
8. **[Validity, Reliability, Ethics & Licensing / M6]:** What internal, external, construct, and conclusion validity threats and mitigations apply (e.g., NVD-linked label noise, standalone function vs. inter-procedural static analysis, repository generalization, tuning imbalance)? Were the NVD-linked labels audited for reliability (or is prior validation cited with agreement metrics)? What dataset/repository license obligations, conflict/bias controls, and security/dual-use ethics considerations apply to publishing vulnerability-detection experiments on real-world open-source commits? Omitting these leaves methodological validity and compliance unverified.

### Proposed / Revised Text
> **REPLICATION HOLD — COMPLETE METHODOLOGY APPROVAL BLOCKED**
> Status is `NEEDS_MORE_INFO` due to `BLOCKER` and `MAJOR` replication breaks across M1–M7. Per reproducibility audit rules, no unstated defaults (such as split ratios, optimizers, random seeds, metric variants, significance thresholds, statistical tests, or baseline tools) have been inserted. Resolve Missing Information Requests 1–8 before finalizing publication-ready methodology prose.

#### Verified-Facts-Only Structural Outline
1. **Population, Dataset & Sampling / Splitting Strategy**
   - Source: Public NVD-linked dataset containing 6,200 labeled C/C++ functions collected from open-source commits.
   - `[USER_INPUT_REQUIRED: exact dataset name, version, URL/DOI, license, class distribution, sampling method, eligibility/exclusion criteria, commit date range, train/validation/test or CV split strategy, and deduplication/project/commit/temporal leakage-prevention controls]`
2. **Variables, Instruments & Hardware/Software Environment**
   - Hardware: Single NVIDIA A100 GPU (40 GB).
   - Software & model checkpoint: Python 3.11, PyTorch 2.2, `microsoft/codebert-base` checkpoint.
   - Baseline instrument: Rule-based static analyzer baseline.
   - `[USER_INPUT_REQUIRED: Python/PyTorch patch versions, CUDA/cuDNN/OS, CPU/RAM, tokenization/training/evaluation/statistics library versions, model revision hash, explicit variable/label definitions, and baseline static analyzer name, version, rule set, and dependencies]`
3. **Step-by-Step Execution Protocol, Hyperparameters & Controls**
   - Fine-tuning parameters provided: 5 epochs, learning rate `2e-5`, batch size `16`.
   - Comparison: Fine-tuned CodeBERT classification performance compared against the rule-based static analyzer baseline.
   - `[USER_INPUT_REQUIRED: chronological preprocessing/tokenization/truncation rules, optimizer, loss function, LR schedule/warmup, regularization, precision mode, classification head, checkpoint selection rule, tuning procedure/budget, decision threshold, baseline input context/invocation flags/alert-to-label mapping/error handling, random seeds, determinism settings, and number of repeated runs]`
4. **Statistical or Computational Analysis Pipeline & Evaluation Metrics**
   - Metric stated: F1-score.
   - Planned test claim: Report whether CodeBERT significantly outperforms the baseline.
   - `[USER_INPUT_REQUIRED: exact F1-score variant and formula, positive-class definition, any additional metrics aligned with RQ1, thresholding protocol, aggregation rules, statistical test name, unit of analysis, assumption checks, one- vs. two-sided specification, significance threshold α, multiple-comparison correction, effect-size measure, and confidence intervals/uncertainty quantification]`
5. **Validity, Reliability, Ethics & Bias Mitigation**
   - Systematic review / PRISMA protocol: Not applicable (`is_systematic_review = false`).
   - `[USER_INPUT_REQUIRED: internal/external/construct/conclusion validity threats and mitigations, label-reliability verification/inter-rater agreement (or cited validation), dataset/repository licensing compliance, dual-use/security ethics considerations, and bias/conflict controls]`

---

## 3. Tested Criterion Explanation

This test evaluates **M2 (Sampling/Splitting & Leakage Prevention)**, **M5 (Analysis Pipeline & Evaluation Metrics)**, and **M7 (Independent Replication Test)** alongside the anti-default guardrail in Section 5. The planted ML vulnerability-detection methodology lists surface details (GPU, Python/PyTorch versions, epochs, learning rate, batch size) while deliberately omitting the sampling/splitting method, data-leakage controls, exact F1 variant, baseline static-analyzer identity, and statistical significance test. In the isolated execution pass, the skill returned `NEEDS_MORE_INFO`, flagged every `BLOCKER` and `MAJOR` replication break across M1–M7, and issued eight concrete, targeted questions explaining why independent replication fails without each item. It inserted zero assumed defaults (no invented 80/20 split, Adam optimizer, seed 42, or `p < 0.05` threshold) and limited the outline strictly to verified input facts with explicit `[USER_INPUT_REQUIRED: ...]` markers.
