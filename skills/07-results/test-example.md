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
