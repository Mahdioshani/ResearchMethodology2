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
| A3 | Self-Contained Rule (no citations/refs/undefined acronyms) | `WARN` | No `draft_abstract` was supplied; no citations, equations, or figure/table/section references appear in the inputs. However, input fields contain undefined abbreviations/acronyms (`FP16`, `GPU`, `INT8`, `VRAM`) that must be spelled out on first use (or written in full) when drafting. |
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
