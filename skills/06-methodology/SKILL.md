---
name: 06-methodology
description: Audits alignment between research questions and research design and checks reproducibility across sampling/splitting, instruments/environment, execution protocol, analysis pipeline, and validity/ethics/PRISMA criteria, flagging every replication break without assuming defaults.
version: 1.2.0
---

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
