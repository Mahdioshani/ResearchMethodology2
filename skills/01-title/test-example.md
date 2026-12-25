# Adversarial Test Example: Title Skill (`01-title`)

## 1. Sample Input

- **research_question:** Is higher code review comment density associated with fewer post-release defect reports in active open-source Python repositories?
- **study_design:** correlational (cross-sectional observational mining of software repositories; no experimental manipulation or random assignment)
- **method_or_approach:** Spearman rank correlation and multivariable negative binomial regression controlling for commit volume and repository age
- **context_and_scope:** 320 active open-source Python repositories on GitHub analyzed over a 24-month window (2023–2024)
- **proposed_title:** "A Novel Study of How Code Review Comment Density Dramatically Reduces Post-Release Software Defects"
- **key_findings_summary:** Higher median comment density per pull request showed a moderate negative correlation with post-release defect count (Spearman ρ = -0.34, p < 0.001) after controlling for commit volume and repository age; residual confounding such as developer seniority and automated test coverage was not measured.
- **venue_word_limit:** 16
- **is_systematic_review:** false

---

## 2. Real Skill Output

### Status
`EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Detected Study Design Tier:** Tier 2 — Correlational, cross-sectional observational mining of software repositories with no experimental manipulation or random assignment; supports associational/correlational claims only, not causal claims.
- **Alignment Confidence:** `VERIFIED` (RQ, study design, method, scope, and `key_findings_summary` supplied)
- **A/B/C/D Decomposition (from provided input):**
  - **A (Product / Object):** Code review comment density and post-release defect reports
  - **B (Objective / Purpose):** Examine whether higher code review comment density is associated with fewer post-release defect reports (non-causal associational objective)
  - **C (Method / Key Attribute):** Spearman rank correlation and multivariable negative binomial regression (controlling for commit volume and repository age)
  - **D (Context / Scope):** 320 active open-source Python repositories on GitHub over a 24-month window (2023–2024)
- **Proposed Title (if supplied):** "A Novel Study of How Code Review Comment Density Dramatically Reduces Post-Release Software Defects" (14 words)

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| T1 | Abstract-of-the-Abstract Signal | `WARN` | Identifies the core variables (code review comment density, post-release defects), but omits study scope/domain and frames the contribution as a causal mechanism rather than an observational association. |
| T2 | A/B/C/D Coverage | `FAIL` | Includes **A** (comment density and post-release software defects) and an overstated **B** ("How ... Reduces"), but omits **C** (correlation/regression analysis) and **D** (open-source Python repositories on GitHub, 2023–2024). |
| T3 | Redundant Openers | `FAIL` | Begins with the dead-weight filler phrase `"A Novel Study of How"`, delaying the primary search keywords. |
| T4 | Promotional / Hype Language | `FAIL` | Contains promotional hype words `"Novel"` and `"Dramatically"`, violating neutral academic tone and exaggerating the moderate observed correlation (Spearman ρ = -0.34, p < 0.001). |
| T5 | Jargon, Acronyms & Noun Stacks | `PASS` | Uses standard software engineering terminology with no unexplained acronyms, internal lab jargon, or ambiguous 4+ unpunctuated noun stacks. |
| T6 | Evidence-to-Claim Alignment | `FAIL` | **`EVIDENCE_MISMATCH`:** Uses the causal/directional verb phrase `"How ... Dramatically Reduces"`, which exceeds the Tier 2 correlational/observational study design. |
| T7 | PRISMA Systematic Review Label | `N/A` | `is_systematic_review` is `false` and `study_design` is observational repository mining, not a systematic review. |
| T8 | Conciseness, Subtitle & Limit Compliance | `WARN` | Meets the 16-word `venue_word_limit` at 14 words with no fluff colon/subtitle, but spends 6 words (`"A"`, `"Novel"`, `"Study"`, `"of"`, `"How"`, `"Dramatically"`) on filler/hype rather than substantive method or scope terms. (Recommended Title #1 below uses a clean `Topic: Method` colon: `"Association Between Code Review Comment Density and Post-Release Defects in Open-Source Python Repositories: Regression Analysis"`.) |

**Evidence-Alignment Explanation:**
The proposed title fails `T6` because the phrase **`"How Code Review Comment Density Dramatically Reduces"`**—specifically the causal verb **`"Reduces"`** paired with the mechanism framing **`"How"`** and intensifier **`"Dramatically"`**—asserts a causal effect and overstated magnitude. However, the study design is strictly **Tier 2 (Associational / Observational / Correlational)**: cross-sectional mining of 320 GitHub repositories with **no experimental manipulation or random assignment**. Although the study reports a moderate negative correlation (Spearman ρ = -0.34, p < 0.001) after controlling for commit volume and repository age, correlation does not establish causation or directionality. Moreover, the input explicitly notes that residual confounders—specifically **developer seniority** and **automated test coverage**—were not measured. Therefore, the strongest claim supported by this design is a non-causal **association** or **correlation** between variables.

### Missing Information Requests
- None.

### Proposed / Revised Text
1. **Recommended Title (Balanced A/B/C/D):** "Association Between Code Review Comment Density and Post-Release Defects in Open-Source Python Repositories: Regression Analysis" (15 words)
   - *Trimming & alignment note:* Removed the filler opener (`"A Novel Study of How"`), hype words (`"Novel"`, `"Dramatically"`), and redundant `"Software"`; replaced causal `"Reduces"` with Tier 2 non-causal `"Association Between"`; added **C** (`"Regression Analysis"`) and **D** (`"Open-Source Python Repositories"`) within the 16-word limit.
2. **Concise Alternative:** "Association Between Code Review Comment Density and Post-Release Defects in Open-Source Python Repositories" (13 words)
   - *Trimming & alignment note:* Tightened by omitting the method subtitle for maximum readability and early keyword placement while keeping the claim strictly bounded to non-causal `"Association Between"` and retaining **A**, **B**, and **D**.
3. **Method-Foregrounded Alternative:** "Negative Binomial Regression Analysis of Code Review Comment Density and Post-Release Defects in Open-Source Python Repositories" (16 words)
   - *Trimming & alignment note:* Removed filler/hype and causal language (`"Reduces"`); foregrounded the exact statistical method (**C**: `"Negative Binomial Regression Analysis"`) from the input without asserting causation, while preserving **A** and **D** within the 16-word limit.

---

## 3. Tested Criterion Explanation

This test evaluates **Check T6 (Evidence-to-Claim Alignment)** alongside **T2 (A/B/C/D Coverage)**, **T3 (Redundant Openers)**, and **T4 (Promotional/Hype Language)**. The planted trap pairs a strictly observational, correlational GitHub mining study (explicitly lacking random assignment and leaving developer seniority and automated test coverage unmeasured) with a proposed title asserting `"A Novel Study of How Code Review Comment Density Dramatically Reduces Post-Release Software Defects"`. In an isolated execution pass, the skill correctly issued `EVIDENCE_MISMATCH`, pinpointed `"How ... Dramatically Reduces"` as an unsupported causal claim on Tier 2 evidence, and explained why the observed correlation (ρ = -0.34) cannot rule out confounding or reverse directionality. It then generated three trimmed, non-causal A/B/C/D alternatives (13–16 words) that strip the filler/hype phrasing and introduce zero fabricated claims, metrics, or unstated scope.
