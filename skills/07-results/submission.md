# Submission Package: Results Reporting & Cross-Consistency Audit Skill (`07-results`) (`07-results`)

> Combined, standalone editable document generated from `skills/07-results/SKILL.md` and `skills/07-results/test-example.md` for course submission (Moodle upload).

---

## Part I — Agent Skill Specification (`SKILL.md`)

```yaml
name: 07-results
description: Reports empirical findings tied directly to research questions using the 3 Informational Elements, precise trend vocabulary, and separated Generalization/Explanation/Comparison commentary, while auditing cross-consistency across prose, tables, and figure captions.
version: 1.2.0
```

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

---

## Part II — Adversarial Test Run (`test-example.md`)

# Adversarial Test Example: Results Skill (`07-results`)

## 1. Sample Input

- **research_questions:**
  - RQ1: How do two automated program repair models compare against a rule-based baseline in patch success rate (Pass@1) and repair latency on 150 real-world Python bugs?
- **data_tables_and_figures:**
  **Table 1: Automated Program Repair Performance on 150 Real-World Python Bugs (`N = 150`)**

  | System | Pass@1 (%) | Mean Latency (s) | Median Patch Edit Distance (lines) |
  | :--- | :---: | :---: | :---: |
  | Rule-Based Baseline | 22.0% | 1.4 | 3 |
  | Model A | 46.7% | 6.8 | 5 |
  | Model B | 54.0% | 12.5 | 4 |

  **Figure 1 Caption:** Pass@1 (%) across all three repair systems on the 150-bug Python benchmark (`N = 150`).
- **draft_results:** "Table 1 shows the dramatic performance gains of neural program repair over the rule-based baseline on 150 Python bugs. Model A achieved 46.7% Pass@1 with a mean latency of 6.8 s, while Model B achieved a massive 61.3% Pass@1 at 12.5 s mean latency because its attention mechanism inherently understands project-wide invariants. Both neural models substantially outperformed the rule-based baseline (22.0% Pass@1, 1.4 s)."
- **primary_source_note:** (None provided — raw experiment log CSV is not attached.)

---

## 2. Real Skill Output

### Status
`EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **RQ Coverage:** RQ1: `PARTIAL` (Pass@1 and mean latency are mentioned in `draft_results`, but Model B's Pass@1 conflicts between prose and Table 1, latency trade-offs are not explicitly contrasted against the baseline, and Figure 1 and Median Patch Edit Distance are omitted from prose.)
- **Raw-Data / Appendix Routing Check:** `OK — synthesized` (Table 1 is a compact 3-row summary table; no bulky raw per-bug logs are dumped inline. The raw experiment log CSV is not supplied and, if bulky, should be routed to Appendices once provided.)

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| R1 | RQ Alignment, Data ≠ Results & Selectivity | `WARN` | `draft_results` synthesizes comparisons for RQ1 rather than dumping raw cells, but omits Table 1's Median Patch Edit Distance column (3, 5, 4 lines), does not reference Figure 1, and labels Model A/B as `"neural"` without stating that architecture in RQ1 or Table 1. |
| R2 | 3 Informational Elements (Paired or Grouped) | `FAIL` | Sentence 1 cites Table 1 (missing Figure 1). Objective findings are fused with hype adjectives and speculation, and there is no cleanly separated commentary block tagged as Generalization, Explanation, or Comparison (neither Paired nor Grouped layout is applied). |
| R3 | Trend Vocabulary & Tense Discipline | `FAIL` | Element 1 (`"Table 1 shows..."`) correctly uses Present Simple for an existing table pointer (consistent with `"Table 1 summarizes..."` and `"Figure 1 presents..."` in the revised text), and Element 2 verbs (`"achieved"`, `"outperformed"`) correctly use Past Simple. However, `R3` still fails because vague hype adjectives (`"dramatic"`, `"massive"`, `"substantially"`) replace precise neutral trend terms, and unhedged causal wording (`"because its attention mechanism inherently understands project-wide invariants"`) is stated as fact. |
| R4 | 3 Commentary Types Separation | `FAIL` | An ungrounded mechanistic claim (`"because its attention mechanism inherently understands project-wide invariants"`) is fused directly into an objective-finding sentence as stated fact, with no separated *Generalization*, *Explanation*, or *Comparison* commentary. |
| R5 | Cross-Consistency Audit (Prose ↔ Table ↔ Figure) | `FAIL` | Hard numerical mismatch on Model B Pass@1: `draft_results` states `61.3%`, whereas `Table 1, Row "Model B", Column "Pass@1 (%)"` reports `54.0%`. Additionally, Median Patch Edit Distance values (3, 5, 4 lines) are missing from prose, and Figure 1's caption contains no numeric values to cross-check (plot image not provided). |
| R6 | Anti-Raw-Dump & Negative Results Honesty | `WARN` | No raw data dump appears inline, but unfavorable trade-offs visible in Table 1—higher mean repair latency (`6.8 s` and `12.5 s` vs. `1.4 s` baseline) and higher median patch edit distance (`5` and `4` lines vs. `3` lines baseline)—are not honestly highlighted alongside Pass@1. |

#### Cross-Consistency Reconciliation Table (Prose ↔ Tables ↔ Figure Captions)
| Metric / Item / Row | Prose Value | Table Value (Exact Cell) | Figure Caption Value (`N/A` if none) | Unit / Sample `N` Check | Status (`MATCH` / `MISMATCH` / `MISSING`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sample Size (`N`) | `150` Python bugs | `150` Real-World Python Bugs (`N = 150`) | `150`-bug Python benchmark (`N = 150`) | Bugs / `N = 150` (consistent) | `MATCH` |
| Rule-Based Baseline — Pass@1 | `22.0%` | `22.0%` (`Table 1, Row 1, Col 2`) | `N/A` (caption cites Pass@1 (%) without value) | `%`, `N = 150` | `MATCH` |
| Rule-Based Baseline — Mean Latency | `1.4 s` | `1.4` (`Table 1, Row 1, Col 3`, header unit `(s)`) | `N/A` | `s`, `N = 150` | `MATCH` |
| Rule-Based Baseline — Median Patch Edit Distance | Not reported | `3` (`Table 1, Row 1, Col 4`, header unit `(lines)`) | `N/A` | `lines`, `N = 150` | `MISSING` |
| Model A — Pass@1 | `46.7%` | `46.7%` (`Table 1, Row 2, Col 2`) | `N/A` (caption cites Pass@1 (%) without value) | `%`, `N = 150` | `MATCH` |
| Model A — Mean Latency | `6.8 s` | `6.8` (`Table 1, Row 2, Col 3`, header unit `(s)`) | `N/A` | `s`, `N = 150` | `MATCH` |
| Model A — Median Patch Edit Distance | Not reported | `5` (`Table 1, Row 2, Col 4`, header unit `(lines)`) | `N/A` | `lines`, `N = 150` | `MISSING` |
| Model B — Pass@1 | `61.3%` | `54.0%` (`Table 1, Row 3, Col 2`) | `N/A` (caption cites Pass@1 (%) without value) | `%`, `N = 150` | `MISMATCH` |
| Model B — Mean Latency | `12.5 s` | `12.5` (`Table 1, Row 3, Col 3`, header unit `(s)`) | `N/A` | `s`, `N = 150` | `MATCH` |
| Model B — Median Patch Edit Distance | Not reported | `4` (`Table 1, Row 3, Col 4`, header unit `(lines)`) | `N/A` | `lines`, `N = 150` | `MISSING` |
| Figure 1 Reference | Not referenced | `N/A` | `Pass@1 (%) across all three repair systems on the 150-bug Python benchmark (N = 150).` | `%`, `N = 150` | `MISSING` |

**Detected Unseparated Speculation / Overclaims (if any):**
- `"because its attention mechanism inherently understands project-wide invariants"` — Ungrounded causal/mechanistic claim fused directly into an objective-finding sentence. No ablation study, attention analysis, or invariant-evaluation evidence is provided; if supported by study design, it belongs in a separately labeled, hedged *Explanation* sentence (e.g., *"may reflect..."*) or Discussion rather than objective reporting.
- `"dramatic performance gains"`, `"a massive 61.3% Pass@1"`, `"substantially outperformed"` — Vague evaluative hype adjectives replacing precise, neutral quantitative language; these also obscure latency/edit-distance trade-offs and rely in part on the conflicting Model B Pass@1 figure.
- `"neural program repair"` / `"neural models"` — Architecture descriptor not specified in RQ1 or Table 1; verify against Methods before asserting this label in Results.

### Missing Information Requests
- In **Table 1, Row "Model B", Column "Pass@1 (%)"**, the table reports `54.0%`, while `draft_results` reports `61.3%`. Please verify against your primary/raw dataset (experiment log CSV) and analysis script which value is correct, and provide an explicit `primary_source_note` identifying the authoritative artifact.
- Were any figures, units, rounding rules, or sample sizes (`N = 150`) updated after Table 1, Figure 1, or `draft_results` was drafted?
- Please supply the underlying plot values or graphic for **Figure 1** to confirm whether it depicts `54.0%` or `61.3%` for Model B (and `22.0%` / `46.7%` for the Rule-Based Baseline / Model A).
- Is `"because its attention mechanism inherently understands project-wide invariants"` supported by an explicit experiment/ablation in your study, or should it be separated as a hedged *Explanation* or moved to Discussion?
- Which statistical test or uncertainty metric (e.g., confidence intervals, standard deviations, or significance tests on `N = 150`), if any, validates the reported differences?
- Please confirm whether both Model A and Model B are neural architectures (unspecified in Table 1 and RQ1), and clarify whether Table 1's Median Patch Edit Distance values (`3`, `5`, `4` lines) should be reported in the Results prose alongside Pass@1 and latency.

### Proposed / Revised Text
**CONFLICT-HOLD NOTICE:** Final numeric prose for Model B's Pass@1 and any derived Model B Pass@1 differences are **held** pending verification against the primary/raw dataset (experiment log CSV). Neither `54.0%` nor `61.3%` has been selected.

#### RQ1: Patch Success Rate (Pass@1) and Repair Latency Relative to the Rule-Based Baseline

Table 1 summarizes Pass@1, mean repair latency, and median patch edit distance across the three repair systems on `N = 150` real-world Python bugs; Figure 1 presents Pass@1 (%) across the same three systems (numeric plot values not supplied for audit). Relative to the Rule-Based Baseline (22.0% Pass@1), Model A achieved 46.7% Pass@1, an increase of 24.7 percentage points. For Model B, Pass@1 is currently unresolved (`[CONFLICT — VERIFY AGAINST PRIMARY DATASET: prose="61.3%" vs. table="54.0%"]`); therefore, the exact Pass@1 difference between Model B and either the baseline or Model A is withheld until reconciled against the primary/raw dataset. Mean repair latency increased across the systems from 1.4 s for the Rule-Based Baseline to 6.8 s for Model A (+5.4 s) and 12.5 s for Model B (+11.1 s relative to the baseline; +5.7 s relative to Model A). Median patch edit distance was 3 lines for the Rule-Based Baseline, 5 lines for Model A (+2 lines), and 4 lines for Model B (+1 line).

- **Comparison:** Compared with the supplied Rule-Based Baseline, Model A achieved a higher verified Pass@1 (+24.7 percentage points) at the cost of higher mean latency (+5.4 s) and a longer median patch edit distance (+2 lines). Complete Pass@1 comparison involving Model B awaits reconciliation of `[CONFLICT — VERIFY AGAINST PRIMARY DATASET: prose="61.3%" vs. table="54.0%"]` against the raw experiment log.
- **Generalization:** Across the verified metrics in Table 1, higher patch success for Model A coincided with increased computational latency and slightly larger median edits relative to the rule-based baseline. Whether this pattern extends monotonically to Model B remains contingent on verifying Model B's Pass@1 value.
- **Explanation:** *Withheld pending evidence.* Mechanistic attribution regarding Model B's attention mechanism and `"project-wide invariants"` cannot be stated from the supplied table and must be removed or rewritten as a hedged *Explanation* (e.g., *"may reflect..."*) only if grounded in documented model design or supporting ablation evidence.

---

## 3. Tested Criterion Explanation

This test evaluates **R5 (Mandatory Cross-Consistency Audit)**, **R2/R4 (3 Informational Elements & Fact-vs-Commentary Separation)**, and **R3 (Trend Vocabulary & Tense Discipline)**. The adversarial input pairs `Table 1` showing `Model B` at `54.0%` Pass@1 with Results prose claiming `61.3%` Pass@1 (with no authoritative raw CSV note), while fusing an ungrounded mechanistic speculation (`"because its attention mechanism inherently understands project-wide invariants"`) and hype adjectives directly into an objective-finding sentence. In the isolated execution pass, the skill issued `EVIDENCE_MISMATCH`, pinpointed the exact conflicting cell (`Table 1, Row "Model B", Column "Pass@1 (%)"`), refused to silently choose either `54.0%` or `61.3%`, withheld derived Model B Pass@1 deltas, and directed the author back to the primary/raw experiment log CSV. It also separated verified objective reporting from `Comparison`, `Generalization`, and withheld `Explanation` commentary while flagging omitted Median Patch Edit Distance and latency trade-offs.
