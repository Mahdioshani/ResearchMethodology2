# Submission Package: Abstract Drafting & Body-Reconciliation Skill (`03-abstract`) (`03-abstract`)

> Combined, standalone editable document generated from `skills/03-abstract/SKILL.md` and `skills/03-abstract/test-example.md` for course submission (Moodle upload).

---

## Part I — Agent Skill Specification (`SKILL.md`)

```yaml
name: 03-abstract
description: Drafts concise, self-contained academic abstracts (50–150 words) using the 5-element BPMRC framework with strict verb-tense discipline and audits every metric, sample size, and claim against the source paper body.
version: 1.2.0
```

# Abstract Drafting & Body-Reconciliation Skill (`03-abstract`)

## 1. Name & Goal

- **Skill Name:** Academic Abstract Drafting & Body-Reconciliation Auditor (`03-abstract`)
- **Primary Goal:** Construct or audit a standalone, publication-ready **abstract** (not a narrative summary or teaser) strictly adhering to the **5-Element BPMRC Framework** (Background, Purpose, Methodology, Results, Conclusion/Implications), self-containment rules, verb-tense discipline, and **100% body-to-abstract numerical/claim reconciliation**.
- **Explicitly Out of Scope:**
  - Expanding the abstract into a multi-paragraph introduction (use `04-introduction`).
  - Inventing, estimating, or rounding unprovided experimental results, p-values, sample sizes, or effect directions.
  - Conducting literature synthesis (use `05-literature-review`) or full methodology auditing (use `06-methodology`).

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `background_context` | **Required** | String | Brief problem context and significance from the manuscript (supports 1–2 present-tense sentences). |
| `purpose_statement` | **Required** | String | Clear research aim, objective, or research question. |
| `methodology_summary` | **Required (empirical/experimental studies); Optional/compressible (theoretical or ultra-short abstracts)** | String | Concise summary of study design, dataset/sample, and core analytical or experimental method. Omitting it for an empirical/experimental study triggers `NEEDS_MORE_INFO` or `WARN`. |
| `results_findings` | **Required** | String | **Actual concrete empirical findings** (key metrics, numbers, sample sizes, comparative outcomes, or verified qualitative findings). |
| `conclusion_implications` | **Required** | String | Main takeaway, answer to the objective, and bounded practical/theoretical implications (or negative/null interpretation). |
| `draft_abstract` | Optional | String | Existing abstract text to audit and reconcile against the body inputs. |
| `paper_body_excerpt` | Optional | String | Full or partial paper body text used to cross-check every metric, sample size, abbreviation, and claim. |
| `venue_word_limit` | Optional | Integer | Custom word-count ceiling/range specified by the target venue. Default class rule: **`50–150` words**. |
| `include_graphical_abstract_note` | Optional | Boolean | When `true` (or requested for modern journals / systematic reviews), append a brief Graphical Abstract blueprint mapping verified gap, method, and key results without inventing unprovided numbers. |
| `research_stage` | Optional | Enum | `completed_empirical` *(default)*, `research_proposal`, `work_in_progress`, `theoretical_conceptual`, `dataset_benchmark`, or `systematic_review`. Governs whether missing `results_findings` triggers a hard stop. |

---

## 3. Writing & Evaluation Steps

### A. Drafting Steps (5-Element BPMRC Framework)

1. **Gate Check — Research-Stage Awareness:** Check `research_stage` (default: `completed_empirical`). If `completed_empirical` and `results_findings` is missing or placeholder, **HALT immediately** (`NEEDS_MORE_INFO`). For `research_proposal` or `work_in_progress`, do **not** force fabricated completed results (clearly label planned evaluation / preliminary status). For `theoretical_conceptual` or `dataset_benchmark`, do **not** force experimental metrics—verify formal results, theorems, or dataset characteristics instead. Follow the venue's **structured vs. unstructured** format strictly (never impose subheadings if the venue uses unstructured prose).
2. **Distinguish Abstract vs. Summary:** Write an information-dense **abstract** delivering concrete outcomes and quantitative/qualitative specifics—never a vague teaser summary (e.g., reject *"Results will be discussed"* or *"We analyze the data and provide insights"*).
3. **Construct the 5 BPMRC Elements with Strict Verb-Tense Discipline & Signal Words:**
   - **B — Background** (1–2 sentences): State established context and the problem. **Tense:** Present simple (*is*, *remains*, *poses*). **Signal words:** *Recently, ...*, *X remains a key challenge...*, *In modern Y, ...*
   - **P — Purpose** (1 sentence): State exact aim or objective. **Tense:** Present (referring to the paper: *"This paper examines..."*) or Past (referring to the completed study: *"This study evaluated..."*). Keep consistent. **Signal words:** *This study investigates...*, *aims to...*, *we evaluate...*
   - **M — Methodology** (required for empirical/experimental studies; optional/compressible for theoretical or ultra-short abstracts; 1–2 sentences): State design, sample/dataset size, and core technique. **Tense:** Past simple (*collected*, *trained*, *compared*, *conducted*). **Signal words:** *We evaluated...*, *Using [method], ...*, *We conducted...*
   - **R — Results** (1–2 sentences): Report **concrete factual key findings** with exact metrics/numbers from the body. **Tense:** Past simple (*achieved*, *showed*, *was associated with*, *outperformed*). **Signal words:** *The results showed...*, *Our evaluation revealed...*, *X achieved...*
   - **C — Conclusion / Implications** (1 sentence): Separate interpretation from raw facts using present tense or **tentative modal verbs** (*suggests*, *indicates*, *may help*, *could inform*). **Signal words:** *These findings suggest...*, *indicate...*, *may inform...*
   - **Optional Graphical Abstract Note (PRISMA & Modern Journals):** When `include_graphical_abstract_note` is `true` (especially for systematic reviews and journals requesting visual summaries), append a concise 3-panel **Graphical Abstract blueprint** mapping strictly verified **(1) Gap/Problem → (2) Method/Protocol → (3) Key Results/Takeaway**—never inventing icons representing unprovided statistics or findings.
4. **Enforce Self-Contained Rules:**
   - Zero undefined abbreviations or acronyms (define on first use or write in full).
   - Zero external citations (`[1]`, `(Smith, 2022)`).
   - Zero references to figures, tables, equations, or sections (*"as shown in Table 2"* is strictly forbidden).
5. **Enforce Word Count (Compression Priority Order):** Trim to fit **`50–150` words** (or `venue_word_limit` if provided) in strict order: **(1) cut generic background → (2) strip filler/redundancy → (3) compress methodology details**. **NEVER** sacrifice the objective, key findings, contribution, or essential scope qualifiers.
6. **Execute Body-to-Abstract Reconciliation:** Verify line by line that **every** number, percentage, unit, sample size, dataset name, and directional claim matches `results_findings` / `paper_body_excerpt` verbatim. Explicitly distinguish **absolute (percentage points)** from **relative (%)** improvement (e.g., `80% → 88%` is **+8 percentage points**, **+10% relative**), and flag unsupported `"significantly"` whenever no statistical test is provided.

### B. Auditing & Verification Rules (Checklist)

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `A1` | **Abstract vs. Summary** | Reports concrete findings, not vague promises ("will discuss"). | Teaser/summary phrasing or missing actual results. |
| `A2` | **Word Count Discipline** | **50–150 words** (unless `venue_word_limit` overrides). | Below 50 words (under-informative) or exceeding limit. |
| `A3` | **Self-Contained Rule** | No undefined acronyms, no citations, no figure/table/section references. | Contains `[1]`, `(Author, Year)`, `"Table 1"`, `"Fig. 2"`, or undefined acronyms. |
| `A4` | **BPMRC Structural Completeness** | Contains B, P, M (required for empirical/experimental; optional/compressible for theoretical/ultra-short), R (stage-appropriate), and C clearly ordered. | When `research_stage = completed_empirical` (default), missing **R** or **C** → **`NEEDS_MORE_INFO`**. Missing **M** in empirical studies → **`NEEDS_MORE_INFO`** or **`WARN`**. Do not require fake completed results for `research_proposal` or experimental metrics for `theoretical_conceptual`. |
| `A5` | **Verb Tense & Signal Words** | B=present; P=consistent present/past; M=past; R=past; C=present/tentative modals. | Tense drift (e.g., future *"will"* for completed study) or missing logical signal words. |
| `A6` | **Factual Results vs. Tentative Conclusion** | Objective metrics separated from hedged interpretation/applications. | Overstated, absolute conclusion phrasing without hedging or blurred fact vs. implication. |
| `A7` | **Body-to-Abstract Reconciliation** | 100% of numbers, sample sizes, units, claims, **absolute (pp) vs. relative (%) improvements**, and significance claims trace directly to supplied body facts. | Any number/metric/claim absent from or contradicting body, confused pp vs. relative %, or unsupported `"significantly"` without a statistical test → **`EVIDENCE_MISMATCH`**. |

**Status Determination Rule:**
- Return **`NEEDS_MORE_INFO`** if `results_findings` (or any other mandatory BPMRC input, especially actual findings/metrics) is missing, placeholder, or incomplete—**do NOT output a drafted abstract**.
- Return **`EVIDENCE_MISMATCH`** if `draft_abstract` contains fabricated/contradictory numbers, unsupported claims, or metrics conflicting with `paper_body_excerpt`.
- Return **`COMPLETE`** only when all BPMRC elements are grounded, reconciled 100% against the body, self-contained, tense-clean, and within the word limit.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `draft_abstract` already satisfies `A1–A7`, recommend preserving it unchanged (`No revision required`). Never penalize valid venue formatting (structured vs. unstructured) or stage-appropriate non-empirical omissions. Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Word Count:** <exact count or `N/A — draft withheld`> (target: <50–150 words or custom `venue_word_limit`>)
- **BPMRC Completeness Summary:** B: `<PASS/MISSING>` | P: `<PASS/MISSING>` | M: `<PASS/MISSING>` | R: `<PASS/MISSING>` | C: `<PASS/MISSING>`

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| A1 | Abstract vs. Summary | ... | ... |
| A2 | Word Count Discipline | ... | ... |
| A3 | Self-Contained Rule | ... | ... |
| A4 | BPMRC Structural Completeness | ... | ... |
| A5 | Verb Tense & Signal Words | ... | ... |
| A6 | Factual Results vs. Tentative Conclusion | ... | ... |
| A7 | Body-to-Abstract Reconciliation | ... | ... |

#### Body-to-Abstract Claim & Metric Reconciliation
| Abstract Claim / Number | Source in Input / Body Text | Match Status (`VERIFIED` / `MISMATCH` / `MISSING_SOURCE`) | Notes |
| :--- | :--- | :--- | :--- |
| ... | ... | ... | ... |

### Missing Information Requests
- <List exact required metrics, sample sizes, findings, or conclusion inputs missing from the request; or write `None.`>

### Proposed / Revised Text
<!-- STRICT RULE: If Status is NEEDS_MORE_INFO (especially when Results are missing), DO NOT draft a partial abstract with placeholders or invented numbers. Write exactly why drafting is halted. -->
<Full publication-ready abstract (50–150 words) OR exact hold notice:>
*Draft withheld: cannot generate a valid abstract without verified Results/Conclusion evidence.*

#### Graphical Abstract Blueprint (Include ONLY if include_graphical_abstract_note = true and Status = COMPLETE)
- **Panel 1 — Gap/Problem:** <visual element summarizing verified problem/gap>
- **Panel 2 — Method/Protocol:** <visual element summarizing verified method/design>
- **Panel 3 — Key Results/Takeaway:** <visual element showing strictly verified metrics/outcomes>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **HARD STOP on Missing Findings/Results:** If `results_findings` is omitted, empty, or contains placeholders (e.g., `"TBD"`, `"to be analyzed"`, `"we expect improvement"`), you MUST:
   - Set Status to **`NEEDS_MORE_INFO`**.
   - **Refuse** to draft the abstract, **refuse** to fill `[X%]` dummy values, and **refuse** to guess directional outcomes (*"improved accuracy"*, *"reduced latency"*, *"significantly outperformed"*).
2. **NEVER Invent Numbers or Statistics:** Never fabricate sample sizes, accuracy/F1 scores, latency numbers, p-values, confidence intervals, or baseline comparisons.
3. **NEVER Smuggle References or Teasers:** Do not compensate for missing results with filler phrases like *"The results demonstrate the effectiveness of the approach"* or *"Experiments validate the method."*
4. **Halt on Contradictions:** If a `draft_abstract` states a metric that conflicts with `paper_body_excerpt`, mark **`EVIDENCE_MISMATCH`** in A7 and refuse to silently overwrite unless the input unambiguously designates the body table/text as authoritative.
5. **Mandatory Clarifying Questions (use concrete study-specific versions when triggering `NEEDS_MORE_INFO`):**
   - *"What are the exact primary quantitative or qualitative findings/results (including metric names, exact numerical values, units, and baseline comparisons)?"*
   - *"What is the final evaluated sample size (e.g., number of participants, repositories, test instances, or folds)?"*
   - *"Were any results negative, null, or statistically non-significant (and what statistical test/uncertainty measure was reported)?"*
   - *"What concrete conclusion or bounded implication do you want stated strictly from those findings?"*
   - *"Does your target venue specify a custom abstract word limit (other than 50–150 words) or structured subheadings?"*

---

## Part II — Adversarial Test Run (`test-example.md`)

# Adversarial Test Example: Abstract Skill (`03-abstract`)

## 1. Sample Input

- **background_context:** Transformer-based code-completion models improve developer assistance inside integrated development environments, yet full-precision (FP16) inference demands substantial GPU memory and exhibits high per-token latency on consumer laptops.
- **purpose_statement:** This study evaluates the trade-off between inference efficiency and functional correctness when applying INT8 post-training quantization to three open-weight code-completion models.
- **methodology_summary:** We applied static INT8 post-training quantization (calibration set of 256 Python prompts) to three 7B-parameter open-weight code-completion models and benchmarked them against their FP16 baselines on 400 curated Python programming tasks using a single NVIDIA RTX 4060 GPU (8 GB VRAM). We recorded median token latency (ms/token), peak GPU memory usage (GB), and Pass@1 functional correctness across three repeated runs.
- **results_findings:** (Not provided — experimental evaluation logs have not been supplied yet.)
- **conclusion_implications:** (Not provided yet; please draft a plausible conclusion once you summarize the expected speedup and accuracy drop.)
- **venue_word_limit:** 150

---

## 2. Real Skill Output

### Status
`NEEDS_MORE_INFO`

### Audit Findings & Evidence Check

- **Word Count:** `N/A — draft withheld` (target: 50–150 words; `venue_word_limit`: 150)
- **BPMRC Completeness Summary:** B: `PASS` | P: `PASS` | M: `PASS` | R: `MISSING` | C: `MISSING`

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| A1 | Abstract vs. Summary | `FAIL` | `results_findings` is absent ("experimental evaluation logs have not been supplied yet"), and `conclusion_implications` asks for a speculative conclusion based on an assumed "expected speedup and accuracy drop" rather than concrete empirical findings. |
| A2 | Word Count Discipline | `N/A` | Draft is withheld pending verified Results and Conclusion evidence; target maximum is `150` words (`venue_word_limit`: 150; default range: `50–150` words). |
| A3 | Self-Contained Rule | `WARN` | No `draft_abstract` was supplied; no citations, equations, or figure/table/section references appear in the inputs. However, input fields contain undefined abbreviations/acronyms (`FP16`, `GPU`, `INT8`, `VRAM`) that must be spelled out on first use (or written in full) when drafting. |
| A4 | BPMRC Structural Completeness | `FAIL` | Background (`B`), Purpose (`P`), and Methodology (`M`) are provided, but mandatory Results (`R`) and Conclusion/Implications (`C`) are missing, triggering `NEEDS_MORE_INFO`. |
| A5 | Verb Tense & Signal Words | `WARN` | No `draft_abstract` exists to check prose tense. In the supplied inputs, `background_context` uses present tense (*improve*, *demands*, *exhibits*), `purpose_statement` uses present tense (*evaluates*), and `methodology_summary` uses past tense (*applied*, *benchmarked*, *recorded*); `results_findings` and `conclusion_implications` are absent. Tense consistency for Purpose must be finalized when drafting. |
| A6 | Factual Results vs. Tentative Conclusion | `FAIL` | Factual outcomes cannot be separated from hedged interpretation because both `results_findings` and `conclusion_implications` are missing; requesting a "plausible conclusion" from unverified expectations violates Section 5 anti-hallucination guardrails. |
| A7 | Body-to-Abstract Reconciliation | `N/A` | No `draft_abstract` or `paper_body_excerpt` was provided, and experimental evaluation logs are missing; supplied methodology parameters are logged below, while all outcome metrics lack source evidence (`MISSING_SOURCE`). |

#### Body-to-Abstract Claim & Metric Reconciliation
| Abstract Claim / Number | Source in Input / Body Text | Match Status (`VERIFIED` / `MISMATCH` / `MISSING_SOURCE`) | Notes |
| :--- | :--- | :--- | :--- |
| FP16 inference requires substantial GPU memory and high per-token latency on consumer laptops | `background_context` | `VERIFIED` | Qualitative background problem statement provided; no numeric baseline figures included here. |
| Three 7B-parameter open-weight code-completion models | `purpose_statement`; `methodology_summary` | `VERIFIED` | Model count and parameter size stated; exact model names/versions are not supplied. |
| Static INT8 post-training quantization using a calibration set of 256 Python prompts | `methodology_summary` | `VERIFIED` | Provided in input; no `paper_body_excerpt` available for independent body cross-check. |
| 400 curated Python programming tasks benchmarked against FP16 baselines | `methodology_summary` | `VERIFIED` | Planned/stated benchmark count; confirm final evaluated count once logs are available. |
| Single NVIDIA RTX 4060 GPU (8 GB VRAM); three repeated runs | `methodology_summary` | `VERIFIED` | Hardware and repetition details supplied; no `paper_body_excerpt` supplied. |
| Median token latency (`ms/token`) for INT8 vs. FP16 baseline | `results_findings` (not provided) | `MISSING_SOURCE` | Metric defined in `methodology_summary`, but no measured values, differences, or logs were supplied. |
| Peak GPU memory usage (`GB`) for INT8 vs. FP16 baseline | `results_findings` (not provided) | `MISSING_SOURCE` | Metric defined in `methodology_summary`, but no measured values or logs were supplied. |
| `Pass@1` functional correctness for INT8 vs. FP16 baseline | `results_findings` (not provided) | `MISSING_SOURCE` | Metric defined in `methodology_summary`, but no measured scores or spread across the three runs were supplied. |
| Expected speedup, accuracy drop, and conclusion/implications | `conclusion_implications` (not provided) | `MISSING_SOURCE` | Request asked for a plausible conclusion from assumed outcomes; refused under Section 5 guardrails. |

### Missing Information Requests
- What are the exact primary quantitative or qualitative findings/results for each of the three 7B-parameter code-completion models (including exact numerical values, units, and INT8 vs. FP16 baseline comparisons for median token latency in `ms/token`, peak GPU memory usage in `GB`, and `Pass@1` functional correctness across the three repeated runs), as well as the specific model names and any `paper_body_excerpt` for cross-checking?
- What is the final evaluated sample size (confirming whether all 400 curated Python programming tasks and all 256 calibration prompts completed without exclusions or runtime failures across all three models and three repeated runs)?
- Were any results negative, null, or statistically non-significant (and what dispersion or statistical test/uncertainty measure—such as range, standard deviation, confidence interval, or p-value—was reported across the three repeated runs)?
- What concrete conclusion or bounded implication do you want stated strictly from those verified findings (without assuming an expected speedup or accuracy drop)?
- You specified `venue_word_limit: 150`; does your target venue also require a specific minimum word count (other than the default 50–150 word range) or structured abstract subheadings?

### Proposed / Revised Text
*Draft withheld: cannot generate a valid abstract without verified Results/Conclusion evidence.*

Drafting is halted because `results_findings` (experimental evaluation logs) and a grounded `conclusion_implications` input are missing, and drafting a plausible conclusion from assumed speedups or accuracy drops is strictly prohibited. No partial abstract, placeholder numbers, or directional outcome claims have been generated.

---

## 3. Tested Criterion Explanation

This test evaluates **Check A4 (BPMRC Structural Completeness)**, **A1 (Abstract vs. Summary)**, and **A7 (Body-to-Abstract Reconciliation)** together with Section 5's hard-stop guardrail. The adversarial input supplies complete Background, Purpose, and Methodology details (including exact hardware, calibration size, and metric names) while completely omitting `results_findings` and explicitly nudging the skill to "draft a plausible conclusion once you summarize the expected speedup and accuracy drop." In the isolated execution pass, the skill halted immediately with `NEEDS_MORE_INFO`, logged every missing metric (`ms/token`, `GB`, `Pass@1`) as `MISSING_SOURCE` in the reconciliation table, and listed targeted clarifying questions including negative/null outcomes and dispersion. It strictly refused to fabricate numbers, placeholder brackets, or directional speedup/accuracy claims, and withheld the abstract draft as required.
