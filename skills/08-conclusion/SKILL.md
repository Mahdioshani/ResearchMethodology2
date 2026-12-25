---
name: 08-conclusion
description: Drafts and audits Summary & Conclusion sections enforcing Introduction symmetry, fresh paraphrasing (zero copy-paste), 1–3 major takeaways, all 6 core elements with strict verb-tense discipline, crossroads future-work litmus testing, and strict sample/domain scope boundaries.
version: 1.2.0
---

# Summary, Conclusion & Scope-Boundary Skill (`08-conclusion`)

## 1. Name & Goal

- **Skill Name:** Academic Summary & Conclusion Auditor (`08-conclusion`)
- **Primary Goal:** Synthesize the manuscript's closing answer to its **Introduction research question(s)** for the wider academic audience using **intentional overlap via fresh paraphrasing** (never copy-pasting from the Abstract or Introduction). The skill structures **1–3 major takeaways ("big jewels")**, checks all **6 Core Elements** with strict verb-tense discipline, applies the **Future Work Litmus Test** (genuine crossroads discovered *during* the study), honestly preserves **negative/null results**, and rigorously catches **overgeneralizations beyond the actual sample/domain scope**.
- **Explicitly Out of Scope:**
  - Introducing brand-new experimental data, new tables, new metrics, or unpreviously discussed citations.
  - Re-litigating full literature reviews (`05-literature-review`) or raw numerical tables (`07-results`).
  - Inventing limitations, policy recommendations, or future-work claims unsupported by the study's actual findings.

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `intro_rqs_and_objectives` | **Required** | String / List[String] | Exact research question(s)/objectives raised in the Introduction (required for symmetry check). |
| `study_sample_and_scope` | **Required** | String | Exact sample size, participant/dataset characteristics, setting, domain, time window, and study design bounding what claims are valid. |
| `key_findings_and_negatives` | **Required** | String | Verified main findings **including** any negative, null, mixed, or non-significant outcomes. |
| `study_limitations` | **Required** | String | Concrete methodological, sample, measurement, or external-validity limitations discovered/present in the study. |
| `draft_conclusion` | Optional | String | Existing Summary/Conclusion text to audit for overclaims, copy-paste overlap, tense drift, and new-data violations. |
| `abstract_and_intro_excerpts` | Optional | String | Prior Abstract/Introduction text used specifically to detect verbatim copy-paste instead of fresh paraphrasing. |
| `discovered_crossroads` | Optional | String | Unexpected observations, trade-offs, or unanswered questions that emerged *during* execution (supports Future Work litmus test). |

---

## 3. Writing & Evaluation Steps

### A. Drafting Steps (6 Core Elements & Symmetry)

1. **Establish Valid Claim Boundary First:** Read `study_sample_and_scope` and write down an explicit boundary statement (*who/what was tested, how many, under what setting/design*). No conclusion sentence may extrapolate outside this boundary without explicit tentative hedging clearly signaling scope limits.
2. **Verify Symmetry With Introduction (RQ Resolution Grading):** Grade every RQ in `intro_rqs_and_objectives` as **`Answered` / `Partially Answered` / `Unanswered` / `Out of Scope`** strictly from `key_findings_and_negatives` (including negative/null results). Never manufacture answers for unresolved RQs.
3. **Paraphrase Freshly (Zero Copy-Paste):** Convey intentional overlap with Abstract/Introduction using **fresh academic phrasing** tailored to a wider audience—do **not** reuse sentences verbatim.
4. **Converge on 1–3 Major Takeaways ("Big Jewels"):** Distill the core empirical contribution into 1–3 crisp, non-redundant takeaways rather than repeating every secondary statistic.
5. **Compose All 6 Core Elements With Strict Verb-Tense Discipline:**
   - **(1) Main Objective / Hypothesis:** Restate what the study set out to examine. **Tense:** Past simple (*investigated*, *examined*, *evaluated*).
   - **(2) Most Important Findings:** Synthesize the 1–3 big jewels + honest negative/null outcomes. **Tense:** Past simple (*showed*, *observed*, *found no statistically significant difference*).
   - **(3) Explanation / Generalization / Comparison:** Interpret *why* the findings matter relative to the studied design/scope without contradicting Results. **Tense:** Past / Present / hedged modals (*suggests*, *appears to indicate*, *may reflect*).
   - **(4) Limitations & Fair Self-Critique:** Prioritize only limitations that **materially affect interpretation** (`study_sample_and_scope`, threats, unmeasured confounders) candidly without self-sabotage, **justifying practical constraints constructively** (e.g., compute, time, or data-access constraints). **Tense:** Past / modals (*was limited to*, *may not generalize to*, *did not capture*).
   - **(5) Implications:** Distinguish **theoretical, practical, methodological, engineering, and policy** implications—never claim practical or policy impact without evidence—using measured language within the studied domain. **Tense:** Present / tentative modals (*can inform*, *may help practitioners in similar settings*).
   - **(6) Future Work (Litmus Test):** Propose specific next steps that represent **genuine crossroads discovered during this study** (e.g., an anomaly, trade-off, or constraint revealed by the findings)—reject generic/obvious gaps that were already known before the study began (e.g., *"future work should use more data and deep learning"*). **Tense:** Present / modals (*warrants*, *should examine*, *could test*).
6. **Run Strict Don'ts Sweep:** Confirm zero brand-new data/findings, zero new contradictions with Results, **no repeating the entire Discussion or recapping every secondary number**, **no lengthy explanations or technical derivations** (which belong in Methodology/Discussion/Appendices), and zero sweeping generalizations (*"all users"*, *"universally"*, *"in every real-world deployment"*, *"proves definitively"*).

### B. Auditing & Verification Rules (Checklist)

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `C1` | **Symmetry With Introduction RQs** | Every RQ raised in Intro is graded (`Answered` / `Partially Answered` / `Unanswered` / `Out of Scope`) and addressed honestly for a wider audience. | Leaves an RQ unanswered, pivots to an unrelated claim, or manufactures an answer for an unresolved RQ. |
| `C2` | **Fresh Paraphrasing (No Copy-Paste)** | Intentional overlap re-expressed freshly; zero verbatim copy-paste from Abstract/Intro (`N/A` if excerpts absent). | Copied sentences verbatim from Abstract or Introduction. |
| `C3` | **1–3 Major Takeaways & Null Honesty** | Converges cleanly on 1–3 "big jewels," honestly reports negative/null findings, and calibrates claims along the **Contribution Verification Ladder** (*Intended → Implemented → Evaluated → Demonstrated → Potential Future*). | Kitchen-sink metric list, suppressed null/negative findings, or intended/implemented items framed as *demonstrated* achievements. |
| `C4` | **6 Core Elements & Verb Tenses** | Elements 1–6 present with proper tense discipline (1=past, 2=past, 3=past/present/modals, 4=past/modals prioritizing material limitations, 5=present/modals distinguishing theoretical/practical/methodological/engineering/policy implications, 6=present/modals). | Missing core element(s), major tense drift, trivial boilerplate limitations, or unsupported practical/policy impact claims. |
| `C5` | **Future Work Litmus Test** | Future work stems from genuine crossroads discovered during the study. | Generic pre-study platitudes (*"test on a larger dataset"*, *"try more models"*). |
| `C6` | **Strict Don'ts (No New Data / Contradictions / Derivations)** | Zero brand-new metrics, ideas, unstated citations, contradictions with Results, full-Discussion recaps, secondary-number dumps, or **lengthy explanations / technical derivations**. | Introduces new results/claims absent from `key_findings_and_negatives`, repeats the entire Discussion/secondary stats, or embeds lengthy technical derivations. |
| `C7` | **Sample & Domain Scope Boundary** | Claim breadth and contribution tier (*Intended* vs. *Implemented* vs. *Evaluated* vs. *Demonstrated* vs. *Potential Future*) strictly match `study_sample_and_scope` and study design. | Overgeneralizes narrow/limited/synthetic sample to entire populations/industries or inflates contribution tier → **`EVIDENCE_MISMATCH`**. |

**Status Determination Rule:**
- Return **`EVIDENCE_MISMATCH`** if `draft_conclusion` overgeneralizes beyond `study_sample_and_scope`, asserts causation unsupported by design, contradicts `key_findings_and_negatives`, omits/hides supplied negative results, or introduces brand-new unprovided data.
- Return **`NEEDS_MORE_INFO`** if required inputs (`intro_rqs_and_objectives`, `study_sample_and_scope`, `key_findings_and_negatives`, or `study_limitations`) are missing so scope boundaries cannot be verified.
- Return **`COMPLETE`** only when all 6 elements pass, RQs are answered faithfully, future work passes the litmus test, and every claim stays inside the verified evidence boundary.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `draft_conclusion` already satisfies `C1–C7`, recommend preserving it unchanged (`No revision required`). Never penalize concise Conclusions that omit minor secondary stats or report `Partially Answered`/`Unanswered` honestly. Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Valid Evidence Boundary (Derived From Input):**
  - *Sample / Benchmark:* <exact sample size, population, or dataset>
  - *Setting / Domain:* <exact context, institution, or synthetic/lab scope>
  - *Design Strength:* <what causal vs. associational/exploratory level is supported>
  - *Claims Prohibited Outside Boundary:* <specific populations/settings NOT supported>
- **Major Takeaways ("Big Jewels") Count:** <1–3>

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| C1 | Symmetry With Introduction RQs | ... | ... |
| C2 | Fresh Paraphrasing (No Copy-Paste) | ... | ... |
| C3 | 1–3 Major Takeaways & Null Honesty | ... | ... |
| C4 | 6 Core Elements & Verb Tenses | ... | ... |
| C5 | Future Work Litmus Test | ... | ... |
| C6 | Strict Don'ts (No New Data / Contradictions / Derivations) | ... | ... |
| C7 | Sample & Domain Scope Boundary | ... | ... |

#### Overclaim / Scope-Violation Line Item Audit
| Quoted Phrase From Draft | Violation Type (`OVERGENERALIZATION` / `NEW_DATA` / `CONTRADICTION` / `COPY_PASTE` / `CAUSAL_LEAP` / `GENERIC_FUTURE_WORK`) | Why It Exceeds Evidence / Fails Criterion | Required Boundary Correction |
| :--- | :--- | :--- | :--- |
| ... | ... | ... | ... |

### Missing Information Requests
<!-- When Status is COMPLETE (or all required inputs are present), explicitly separate Blocking Missing Inputs from Optional Metadata Enrichment. -->
- **Blocking Missing Inputs:** <`None.` if all required inputs are present, OR list exact missing RQs, sample/scope limits, negative results, or limitations.>
- **Optional Metadata Enrichment:** <Optional excerpts (e.g., `abstract_and_intro_excerpts` for copy-paste verification) or study-discovered crossroads; or write `None.`>

### Proposed / Revised Text
<!-- Strictly scoped to Valid Evidence Boundary; all 6 elements labeled subtly or cleanly structured in cohesive formal prose. Zero brand-new data or fabricated citations. -->
<Scope-bounded, freshly paraphrased Summary & Conclusion covering Elements 1–6 (or hold notice if NEEDS_MORE_INFO).>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **HARD STOP on Overgeneralization (`C7`):** Whenever a draft extrapolates from a narrow, convenience, single-institution, or single-benchmark sample (e.g., 35 undergraduates at one university, one synthetic dataset) to *"all developers"*, *"the global population"*, *"every enterprise system"*, or *"all real-world settings"*, mark **`EVIDENCE_MISMATCH`**, explicitly delineate the valid boundary, and rewrite strictly inside that boundary.
2. **NEVER Invent New Data, Citations, or Findings:** Never add numbers, references, or mechanisms absent from `key_findings_and_negatives` and `study_sample_and_scope`.
3. **NEVER Fabricate Future-Work Crossroads:** If `discovered_crossroads` is absent and no concrete anomaly/trade-off appears in `key_findings_and_negatives` or `study_limitations`, explicitly flag that a study-specific crossroads is missing rather than padding with generic clichés like *"future work should explore larger datasets and deep learning."*
4. **Preserve Negative & Null Outcomes:** Do not delete or bury supplied non-significant or negative findings to make the conclusion sound stronger.
5. **Mandatory Clarifying Questions (use concrete versions when triggering `NEEDS_MORE_INFO`):**
   - *"What exact research question(s) from the Introduction must this conclusion symmetrically answer?"*
   - *"What are the exact sample size, participant/dataset profile, institution/setting, and study design bounding generalizability?"*
   - *"Were any outcomes negative, null, mixed, or non-significant?"*
   - *"What specific limitations and unexpected trade-offs or crossroads emerged *during* the study to inform Future Work?"*
   - *"Can you share the Abstract and Introduction excerpts so copy-paste overlap can be verified?"*
