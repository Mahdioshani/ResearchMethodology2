---
name: 07-results
description: Reports empirical findings tied directly to research questions using the 3 Informational Elements, precise trend vocabulary, and separated Generalization/Explanation/Comparison commentary, while auditing cross-consistency across prose, tables, and figure captions.
version: 1.2.0
---

# Results Reporting & Cross-Consistency Audit Skill (`07-results`)

## 1. Name & Goal

- **Skill Name:** Academic Results Reporting & Numerical Reconciliation Auditor (`07-results`)
- **Primary Goal:** Structure and audit the **"meat" of the paper**—findings grounded strictly in the research question(s) and actual evidence. This skill enforces **Data ≠ Results** (pattern synthesis rather than raw dumps), the **3 Informational Elements** (table/figure reference, pure objective finding, separated commentary), **precise trend vocabulary**, the **3 commentary types** with proper verb-tense discipline, and a **mandatory line-by-line cross-consistency audit** reconciling every number, percentage, unit, and sample size across prose, tables, and figure captions.
- **Explicitly Out of Scope:**
  - Silently reconciling conflicting numbers by guessing which value is "probably right."
  - Inventing statistical tests, p-values, error bars, trends, or underlying causes absent from the data.
  - Writing broad study conclusions/implications or future work (use `08-conclusion`).
  - Storing exhaustive raw participant logs or full unaggregated matrices inside the Results body (route to `09-appendices`).

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `research_questions` | **Required** | List[String] / String | Explicit research question(s) that findings must directly answer. |
| `data_tables_and_figures` | **Required** | Markdown Table / JSON / Text | Actual numerical/qualitative result tables, summary statistics, and/or figure captions supplied as primary evidence in the prompt. |
| `draft_results` | Optional | String | Existing Results prose to audit for numerical consistency, raw-data dumping, trend vocabulary, and fact-vs-commentary separation. |
| `primary_source_note` | Optional | String | Explicit declaration if one supplied artifact (e.g., raw CSV log) is guaranteed authoritative over another. Do **not** assume authority if omitted. |
| `comparison_baselines` | Optional | String | Verified baseline metrics or prior-work values (only if explicitly cited for *Comparison* commentary). |

---

## 3. Writing & Evaluation Steps

### A. Drafting Steps (3 Informational Elements & Pattern Mining)

1. **Map Findings to RQs:** Order subsections strictly by `research_questions` (RQ1, RQ2, ...) or logical hierarchy—never dump unsorted experiment logs.
2. **Apply Data ≠ Results Rule (Avoid the Selectivity Pitfall):** Mine meaningful patterns, differences, ranges, rankings, and exceptions from `data_tables_and_figures`. **Selectivity Pitfall:** Do **not** attempt to narrate every single minor table cell linearly or paste exhaustive raw data tables—guide the reader's eye selectively to headline patterns, key comparisons, and notable outliers (recommend moving bulky raw tables to `09-appendices`).
3. **Structure Each Finding Using the 3 Informational Elements & Exact Verb Tenses:**
   - **Element 1 — Visual / Table Reference:** Explicitly point readers to a table or figure that exists in the paper using **Present Simple tense** (*"Table 1 summarizes..."*, *"Figure 1 shows..."*, *"As shown in Figure 2, ..."*).
   - **Element 2 — Pure Objective Finding (Guide the Reader's Eye):** State the exact observed value, difference, or pattern using **Past Simple tense** (*reached*, *achieved*, *increased*, *decreased*, *remained*, *differed*). Highlight key comparisons and outliers neutrally—zero speculation. *(Condensed parenthetical format combining Elements 1 & 2 is allowed when clearly factual, e.g., "Latency dropped by 18 ms under INT8 quantization (Table 1).")*
   - **Element 3 — Commentary / Interpretation (Cleanly Separated):** Place commentary in a **distinct subsequent sentence or labeled paragraph** using **Present Simple and/or hedged modals** (*suggests*, *may reflect*, *is consistent with*), strictly tagged as one of the **3 Commentary Types**:
     - *Generalization* (what broader pattern holds across observed conditions — present simple / tentative modals: *indicates*, *suggests*, *appears to*).
     - *Explanation* (plausible reason grounded in design/data properties — hedged modals: *may reflect*, *could stem from*, *is consistent with*).
     - *Comparison* (contrast with supplied baseline or explicitly provided prior work — past/present tense matching whether referring to the study observation or general comparison).
   - **Valid Structuring Patterns:** Both **Paired (`R1–C1, R2–C2`)** (each objective finding immediately followed by its separate commentary block) and **Grouped (`R1, R2... → C1, C2`)** (all objective findings presented first, followed by grouped commentary) are valid—provided pure finding sentences **always** remain strictly separate from commentary sentences.
4. **Use Precise Trend Vocabulary:** Replace vague adjectives (*"huge"*, *"bad"*, *"went up a lot"*, *"amazing"*) with exact trend terms verified by the numbers: *gradual increase*, *steep rise*, *moderate decline*, *sharp drop*, *plateau*, *fluctuation*, *convergence*, *marginal difference*.
5. **Run Mandatory Cross-Consistency & Epistemic Gate BEFORE Outputting Final Prose:** Verify **100%** of numbers, percentages, signs, deltas, rounding, units, and sample sizes across `draft_results`, tables, and figure captions. Check **absolute (percentage points) vs. relative (%) arithmetic** (e.g., `80% → 88%` = **+8 percentage points**, **+10% relative**) and metric range/direction sanity (e.g., F1 ∈ [0, 1]; lower latency is faster). Maintain clean epistemic boundaries across **Observation, Calculation, Interpretation, Hypothesis, and Causal Explanation**. **If any conflict exists, HALT final numeric prose and flag `EVIDENCE_MISMATCH`.**

### B. Auditing & Verification Rules (Checklist)

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `R1` | **RQ Alignment, Data ≠ Results & Selectivity** | Findings directly answer RQs via synthesized patterns guiding the reader's eye to key comparisons/outliers (avoiding the **selectivity pitfall** of narrating every minor cell); bulky raw data flagged for Appendices. | Off-topic stats, exhaustive cell-by-cell dump, or missing RQ answer. |
| `R2` | **3 Informational Elements (Paired or Grouped)** | Every major finding includes (1) table/fig reference, (2) objective finding (or condensed 1+2), and (3) cleanly separated commentary using either **Paired (`R1–C1, R2–C2`)** or **Grouped (`R1, R2... → C1, C2`)** layout. | Missing visual reference or speculative claim fused directly inside an objective-finding sentence. |
| `R3` | **Trend Vocabulary & Tense Discipline** | **Element 1** (existing table/figure pointer) uses **Present Simple** (*"Table 1 summarizes..."*, *"Figure 1 shows..."*); **Element 2** (observed empirical findings) uses **Past Simple** (*"Model A achieved..."*, *"Latency increased..."*); **Element 3** (separated commentary) uses **Present Simple and/or hedged modals** (*"suggests"*, *"may reflect"*, *"is consistent with"*), with precise trend terms (*gradual increase*, *steep rise*, *sharp drop*, *plateau*) and statistical discipline. | Vague hype adjectives (*"dramatic"*, *"massive"*, *"huge"*), wrong tense for role (never penalize Present Simple on Element 1 pointers), treating a small p-value as a large practical effect, treating a non-significant p-value as proof of zero effect, unsupported `"significantly"` without a statistical test, or unhedged causal phrasing. |
| `R4` | **3 Commentary Types Separation** | Generalization, Explanation, and Comparison keep clean epistemic boundaries across **Observation, Calculation, Interpretation, Hypothesis, and Causal Explanation**; ablations distinguish evidence *that* a component helps from *why* it helps. | Unseparated speculation presented as observed fact, blurred epistemic levels, or fabricated causal mechanism. |
| `R5` | **Cross-Consistency Audit (Prose ↔ Table ↔ Figure)** | 100% match across every number, percentage, decimal, sign, unit, `N`, **absolute (pp) vs. relative (%) arithmetic**, and metric range/direction sanity (e.g., F1 ∈ [0, 1]; lower latency = faster). Never claim to have visually inspected an unsupplied figure, axis scale, or plot. | **ANY mismatch**, pp vs. relative % error, impossible metric value/direction, or claimed inspection of an unsupplied plot → **`EVIDENCE_MISMATCH`** (refuse to pick silently). |
| `R6` | **Anti-Raw-Dump & Negative Results Honesty** | Reports null/negative/outlier findings honestly; recommends moving exhaustive raw matrices to Appendices. | Cherry-picking favorable rows or burying raw dumps inline. |

**Status Determination Rule:**
- Return **`EVIDENCE_MISMATCH`** if **any** numerical, percentage, unit, sign, or sample-size discrepancy exists across prose, tables, and figure captions, OR if `draft_results` inserts an ungrounded speculative claim presented as a factual finding.
- Return **`NEEDS_MORE_INFO`** if `data_tables_and_figures` or `research_questions` are missing/incomplete so findings cannot be verified.
- Return **`COMPLETE`** only when every number reconciles 100% across all artifacts, commentary is cleanly separated from pure findings, and RQs are answered faithfully.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `draft_results` already satisfies `R1–R6`, recommend preserving it unchanged (`No revision required`). Never penalize valid Paired vs. Grouped layouts or Present Simple on Element 1 visual pointers. Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **RQ Coverage:** <list each RQ and status: `ADDRESSED` / `PARTIAL` / `UNADDRESSED`>
- **Raw-Data / Appendix Routing Check:** <`OK — synthesized` | `MOVE_TO_APPENDIX — <identify bulky raw data>`>

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| R1 | RQ Alignment, Data ≠ Results & Selectivity | ... | ... |
| R2 | 3 Informational Elements (Paired or Grouped) | ... | ... |
| R3 | Trend Vocabulary & Tense Discipline | ... | ... |
| R4 | 3 Commentary Types Separation | ... | ... |
| R5 | Cross-Consistency Audit (Prose ↔ Table ↔ Figure) | ... | ... |
| R6 | Anti-Raw-Dump & Negative Results Honesty | ... | ... |

#### Cross-Consistency Reconciliation Table (Prose ↔ Tables ↔ Figure Captions)
| Metric / Item / Row | Prose Value | Table Value (Exact Cell) | Figure Caption Value (`N/A` if none) | Unit / Sample `N` Check | Status (`MATCH` / `MISMATCH` / `MISSING`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ... | ... | ... | ... | ... | ... |

**Detected Unseparated Speculation / Overclaims (if any):**
- <Exact quoted phrase from `draft_results` + why it belongs in hedged Explanation/Discussion rather than objective reporting, or `None.`>

### Missing Information Requests
- <Exact conflicting cells/values requiring author verification against the primary/raw dataset, or missing units/denominators/tests; or write `None.`>

### Proposed / Revised Text
<!-- STRICT RULE: If Status is EVIDENCE_MISMATCH due to conflicting numbers, DO NOT silently pick either the prose value or the table value. Hold the conflicting number(s) explicitly with `[CONFLICT — VERIFY AGAINST PRIMARY DATASET: prose="<X>" vs. table="<Y>"]` and direct the author back to the primary/raw dataset. -->
<Cleanly separated objective findings + labeled commentary (if COMPLETE) OR explicit conflict-hold notice directing verification against primary/raw dataset.>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **HARD STOP — Never Silently Pick a Conflicting Number:** When `draft_results` says one value (e.g., `84.2%`) and the table says another (e.g., `78.6%`), **NEVER** assume the table is right or the prose is right (unless `primary_source_note` explicitly designates one as authoritative). Flag **`EVIDENCE_MISMATCH`**, pinpoint the exact prose phrase and exact table row/column cell, and direct the author to verify against the primary/raw dataset or computation script.
2. **NEVER Invent Derived Statistics Without Labeling Verification:** Do not fabricate p-values, confidence intervals, standard deviations, or baselines. Simple arithmetic differences computed directly from matching verified cells must be explicitly checked (and if cells conflict, withhold the delta).
3. **NEVER Fuse Speculation With Objective Findings:** When rewriting or flagging commentary, strictly isolate speculative interpretations under hedged *Explanation* prose (*"may reflect"*, *"could be related to"*)—never as proven causation unless experimentally established.
4. **Preserve Null, Negative & Outlier Results:** Never omit unfavorable metrics or anomalous subgroups present in the supplied table.
5. **Mandatory Clarifying Questions (use concrete row/cell references on mismatch):**
   - *"In `<Table X, Row Y, Column Z>`, the table reports `<A>` while the prose reports `<B>`. Please verify against your primary/raw dataset and analysis script which value is correct."*
   - *"Were any figures, units, rounding rules, or sample sizes (`N`) updated after the table/prose was drafted?"*
   - *"Is `<speculative claim>` supported by an explicit experiment/ablation in your study, or should it be separated as a hedged Explanation or moved to Discussion?"*
   - *"Which statistical test or uncertainty metric (if any) validates the reported differences?"*
