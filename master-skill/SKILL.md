---
name: 00-master-paper-orchestrator
description: Orchestrates all 9 standalone ResearchMethodology2 skills (01-title through 09-appendices) across dual Cohesive Paper Writing and Existing-Draft Auditing modes using four strictly separated shared input blocks, scientific writing order, Stage-10 cross-section consistency auditing, selective topological re-runs, and strict anti-hallucination guardrails.
version: 1.0.0
---

# Master Paper Writing & Auditing Orchestrator (`00-master-paper-orchestrator`)

## 1. Name, Goal & Dual Operating Modes

- **Skill Name:** Master Paper Writing & Auditing Orchestrator (`00-master-paper-orchestrator`)
- **Primary Goal:** Coordinate the 9 standalone `v1.2.0` academic writing and auditing skills into a single deterministic workflow that enforces shared provenance, strict anti-hallucination guardrails, cross-section numerical and claim parity, and selective dependency-based re-runs when inputs or findings change.
- **Dual Operating Modes:**
  - **Mode A — Cohesive Paper Writing (Single-Request Pipeline):** Accepts one structured research package separated into the 4 mandatory input blocks (Section 2), executes the Pre-Flight Input Gate, runs all 9 standalone skills in scientific writing order (`06 → 07 → 05 → 04 → 08 → 03 → 01 → 02 → 09`), performs **Stage-10 Cross-Section Consistency Audit**, runs selective topological re-runs only if inconsistencies arise (up to 2 passes), and assembles a cohesive, evidence-grounded manuscript package.
  - **Mode B — Existing-Draft Auditing:** Accepts an existing full or partial manuscript draft in the optional `existing_draft` block alongside the 4 shared input blocks, maps each manuscript section to its corresponding standalone skill (`01–09`), audits every section against its exact checklist IDs (`T1–T8`, `K1–K6`, `A1–A7`, `I1–I8`, `L1–L6`, `M1–M7`, `R1–R6`, `C1–C7`, `X1–X8`), executes the Stage-10 Cross-Section Consistency Audit, and outputs prioritized fixes ordered strictly by the 5-tier **Severity Priority Tiering**:
    1. **Scientific Integrity / Fabrication** (fabricated citations, numbers, artifacts, or silent conflict picking)
    2. **Evidence or Methodological Error** (causal overclaim, RQ ↔ Design mismatch, prose/table mismatch, scope overgeneralization)
    3. **Blocking Missing Information** (missing RQs, results, sampling/split/leakage guards, PRISMA checkpoints, or referenced appendices)
    4. **Clarity / Discoverability** (trimming, trend precision, transition cohesion, title complementarity)
    5. **Stylistic Preference** (never elevated to `FAIL` or `EVIDENCE_MISMATCH`)
- **Explicitly Out of Scope:**
  - Fabricating external citations, DOIs, benchmark scores, statistical tests, p-values, hyperparameters, datasets, replacement findings, or supplementary artifacts.
  - Silently editing or weakening any standalone skill rubric (`01–09`).
  - Silently patching prose to hide a contradiction originating inside the user's raw data or draft.
  - Running external web searches or claiming inspection of unprovided full texts, plots, or raw datasets.
- **Standalone Skill Links & Execution Guide (Direct Navigation):**
  - Execution Guide: [EXECUTION_GUIDE.md](./EXECUTION_GUIDE.md)
  - [01-title](../skills/01-title/SKILL.md) (`T1–T8`) · [02-keywords](../skills/02-keywords/SKILL.md) (`K1–K6`) · [03-abstract](../skills/03-abstract/SKILL.md) (`A1–A7`) · [04-introduction](../skills/04-introduction/SKILL.md) (`I1–I8`) · [05-literature-review](../skills/05-literature-review/SKILL.md) (`L1–L6`) · [06-methodology](../skills/06-methodology/SKILL.md) (`M1–M7`) · [07-results](../skills/07-results/SKILL.md) (`R1–R6`) · [08-conclusion](../skills/08-conclusion/SKILL.md) (`C1–C7`) · [09-appendices](../skills/09-appendices/SKILL.md) (`X1–X8`)

---

## 2. Shared Input Schema (Strictly Separated)

The orchestrator MUST receive inputs strictly separated into **four mandatory blocks** (never collapsed into a single unstructured narrative blob), plus the optional Mode B / venue block. Downstream skills may consume **only** the fields explicitly routed to them from these blocks or verified artifacts emitted by upstream skills.

### Block 1 — Research Questions (`research_questions`)
- `rq_list`: Exact numbered research question(s) (RQ1, RQ2, ...), objectives, and/or testable hypotheses (checked for non-double-barreled, answerable, non-leading phrasing).
- `study_scope_and_context`: Target population, domain, system class, dataset/setting boundary, and temporal/geographic limits.
- `research_stage`: `completed_empirical` *(default)* | `research_proposal` | `work_in_progress` | `theoretical_conceptual` | `dataset_benchmark` | `systematic_review`.
- `is_systematic_review`: Boolean (`true` / `false`).
- `topic_maturity` *(optional)*: `emerging` | `moderately_mature` | `mature` (guides M1 vs. M2/M3 balance in `04-introduction`).
- `paper_structure_complexity` *(optional)*: `standard_imrad` | `complex_multi_phase` | `theoretical` | `unusual` (guides optional M5 roadmap in `04-introduction`).

### Block 2 — Sources (`sources`)
- `source_summaries`: Closed-world list of **explicitly supplied** prior-work records. Each record provides: `citation_key`, `authors_year_label` (as supplied), `method_design`, `dataset_sample_size`, `context_assumptions`, `metrics_and_findings`, `reported_limits` (or `Not reported in input`), and optional verified `doi_or_venue`.
- `topic_and_importance`: Grounded background facts/stakes for M1 tied strictly to supplied sources or explicitly verified study context (zero fabricated global statistics).
- `prisma_details` *(required ONLY if `is_systematic_review = true`)*: Source channels (databases vs. registers/other), exact query strings, date limits, deduplication and pre-filtering counts, reports not retrieved, per-reason full-text exclusion counts, `Previous studies` merge count (if update), eligibility criteria, risk-of-bias tool/findings, extracted data items, and synthesis/meta-analysis eligibility procedures.
- `organization_mode` *(optional)*: `thematic` *(default)* | `chronological`.

### Block 3 — Methodology (`methodology`)
- `study_design`: Empirical/computational/theoretical design (e.g., `controlled benchmark experiment`, `correlational`, `observational`, `quasi-experimental`, `case study`, `systematic review`).
- `domain_type`: `ml_ai` | `llm` | `multi_agent` | `software_engineering` | `human_subjects_hci` | `systems_benchmark` | `qualitative` | `theoretical` | `mixed_methods` | `other` (activates only relevant conditional modules in `06-methodology`).
- `population_dataset_sampling`: Source, eligibility/exclusion criteria, exact `N`, sampling procedure, and train/validation/test or temporal splitting + leakage-prevention guards (deduplication, grouping) where applicable.
- `variables_instruments_environment`: Independent/dependent/control variables, instruments/prompts/sensors, exact software/model/library/OS versions, and hardware specs.
- `execution_protocol`: Step-by-step ordered procedure, preprocessing, baselines and budget fairness, hyperparameters, tuning budget, random seeds, repeated runs, and output parsing/invalid-output rules (for `llm`/`multi_agent`).
- `analysis_pipeline`: Exact metric formulas/definitions, aggregation rules, statistical tests, assumption checks, multiple-comparison corrections, significance level `α`, effect sizes, and uncertainty measures. (Never force quantitative tests onto `qualitative` or `theoretical` designs.)
- `validity_reliability_ethics`: Mitigations actually performed vs. residual limitations, inter-rater reliability (if human annotation), IRB/ethics/consent, privacy/anonymization, and data licensing.

### Block 4 — Data & Results (`data_and_results`)
- `data_tables_and_figures`: Primary numerical/qualitative result tables, exact cell counts, units, subgroup rows, and figure captions/values.
- `verified_findings`: Distinct factual findings mapped to RQs, **explicitly preserving negative, null, mixed, outlier, and trade-off outcomes**.
- `primary_source_note` *(optional)*: Explicit declaration designating which artifact is authoritative if conflicts appear. Never assume authority if omitted.
- `study_limitations`: Concrete methodological, sample, measurement, and external-validity limitations grounded in the study.
- `discovered_crossroads` *(optional but strongly recommended)*: Unexpected observations, anomalies, or trade-offs discovered *during* execution (supports the `08-conclusion` `C5` Future Work Litmus Test).
- `supplied_supplementary_materials`: Exact inventory of actually provided supplementary artifacts (`label`, `title`, `type`, `content_status`, `privacy_licensing_note`). May be `[]` / `None` to test No-Appendix Justification (`X2`) or broken-reference detection (`X5`).

### Optional Block — Existing Draft & Venue Constraints (`existing_draft`, `venue_constraints`)
- `existing_draft` *(Mode B)*: Section-labeled manuscript text (`title`, `keywords`, `abstract`, `introduction`, `literature_review`, `methodology`, `results`, `conclusion`, `appendix_refs_and_inventory`) plus `manuscript_excerpt_or_refs` for bidirectional `09-appendices` verification.
- `venue_constraints` *(optional)*: `title_word_limit` (default guideline: 10–16 words), `abstract_word_limit` (default: 50–150 words; structured vs. unstructured), `keyword_count_range` (default: 5–7), `target_database_or_venue`, `venue_appendix_policy`, `include_graphical_abstract_note` (`true`/`false`), `controlled_vocabulary` (only if explicitly supplied).

### Pre-Flight Incomplete-Input Gate & Clarifying Questions

Run this gate **before Step 1**. Do **not** guess defaults, metrics, citations, splits, random seeds, or statistical tests.

| Input Block | Blocking Minimum for Proceeding | If Missing / Incomplete | Affected Skill(s) Halted | Targeted Clarifying Question(s) |
| :--- | :--- | :--- | :--- | :--- |
| **Block 1** (`research_questions`) | Non-empty `rq_list`, `study_scope_and_context`, `research_stage`, `is_systematic_review` | **FULL RUN HALT** (`NEEDS_MORE_INFO`) — unless Mode B draft asserts an active violation (`EVIDENCE_MISMATCH` takes precedence) | All 9 skills (`01–09`) | *"What are the exact numbered RQs/objectives, bounded scope/population, research stage, and systematic-review status (`true`/`false`)?"* |
| **Block 2** (`sources`) | ≥ 2 supplied `source_summaries` (for comparative synthesis) + grounded `topic_and_importance`; `prisma_details` if `is_systematic_review = true` | **PARTIAL HALT** (`NEEDS_MORE_INFO`) on literature/gap skills (unless Mode B draft cites unprovided studies or asserts an unsupported M3 gap, where `EVIDENCE_MISMATCH` takes precedence); never invent external studies | `05-literature-review`, `04-introduction` (M2/M3 gap), and PRISMA checks in `06`/`09` | *"Which specific supplied prior-work summaries (key, method, sample, metrics, findings, limitations) anchor the literature review and M3 gap? If `is_systematic_review = true`, please provide PRISMA 2020 counts, exact query strings, eligibility criteria, and risk-of-bias data."* |
| **Block 3** (`methodology`) | Non-empty `study_design` & `domain_type`, plus paradigm-appropriate reproducibility items (sampling/splitting & leakage guards, environment/versions, ordered protocol/baselines/seeds where applicable, metrics/analysis/tests, validity/ethics; never force ML/quantitative criteria onto `qualitative` or `theoretical` designs) | **PARTIAL HALT** (`NEEDS_MORE_INFO`) on replication-broken subsections (or downstream claim-tier checks if `study_design` is missing); flag `EVIDENCE_MISMATCH` if RQ ↔ Design fails (`M1`) | `06-methodology`, plus downstream `07-results` / `03-abstract` (M) / `01-title` (claim tier) where `study_design`, sample `N`, or metric definitions depend on Block 3 | *"What is the exact study design (causal/experimental vs. correlational/observational/exploratory/qualitative/theoretical/review) and domain type? Please supply any missing paradigm-appropriate reproducibility parameter(s): sampling/split/leakage guard, versions/hardware, hyperparameters/seeds/baselines, metric formulas and analysis/tests (with α/corrections/uncertainty), and validity/ethics details."* |
| **Block 4** (`data_and_results`) | Primary `data_tables_and_figures`, RQ-mapped findings (incl. negatives/nulls), `study_limitations`, and explicit `supplied_supplementary_materials` list (may be `[]`) | **PARTIAL HALT** (`NEEDS_MORE_INFO`) when `research_stage = completed_empirical` (do NOT force fake metrics on `research_proposal`, `work_in_progress`, or `theoretical_conceptual`; for `dataset_benchmark` or `systematic_review`, verify dataset properties or PRISMA synthesis findings respectively) | `07-results`, `08-conclusion`, `03-abstract` (hard stop — no placeholder abstract), `01-title` (provisional only if design exists), `09-appendices` (if refs unclear) | *"Please provide the verified primary tables/figure captions (including exact N, units, and negative/null results), concrete study limitations, discovered crossroads (if any), and the complete inventory of supplied supplementary artifacts (or confirm `None`)."* |
| **Optional Block** (`existing_draft`) | Section-labeled draft text (Mode B only) | Skip Mode B audit checks for absent sections; explicitly distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper"* | Only absent draft sections in Mode B | *"Please confirm whether the omitted section(s) should be treated as absent from this excerpt only or genuinely missing from the manuscript."* |

---

## 3. 9-Skill Execution Pipeline, Handoff Map & Verified-Findings-to-Abstract Walkthrough

In empirical paper writing, **writing order differs from reading order**. Execute all 9 standalone skills in the exact topological order below (in **Mode B**, map existing manuscript sections to the same 9 skills, evaluate their exact checklist IDs, and pass outputs into Stage 10):

| Order | Skill (with relative link) | Exact Inputs Consumed | Exact Output Artifacts Produced | Downstream Consumer(s) (Where Output Is Used) |
| :---: | :--- | :--- | :--- | :--- |
| **1** | [06-methodology](../skills/06-methodology/SKILL.md) (`M1–M7`) | Block 1 (`rq_list`, `is_systematic_review`), Block 3 (`study_design`, `domain_type`, `methodology`), optional `existing_draft.methodology`, Block 2 (`prisma_details` if review) | `methodology_audit` (`M1–M7`), `rq_design_matrix` (locked `N`, baselines, metrics, tests, claim-tier ceiling), `approved_methodology_text`, `appendix_candidates_from_method` (prompts/configs/query strings) | `07-results` (locks `N`, metric definitions, tests, baselines), `04-introduction` (M4b method scope), `03-abstract` (BPMRC `M`), `01-title` (claim tier & Element C), `02-keywords` (fallback method grounding), `09-appendices` (routes bulky configs/prompts/PRISMA strings) |
| **2** | [07-results](../skills/07-results/SKILL.md) (`R1–R6`) | Block 1 (`rq_list`), Block 4 (`data_tables_and_figures`, `verified_findings`, `primary_source_note`), `rq_design_matrix` from Step 1, optional `existing_draft.results` | `results_audit` (`R1–R6`), `reconciliation_table` (prose ↔ table ↔ figure), **`verified_findings_register`** (RQ-mapped pure findings + separated commentary + negative/null flags + pp vs. rel-% checks), `approved_results_text`, `raw_data_appendix_flags` | `08-conclusion` (verified findings + nulls for takeaways & RQ grading), `03-abstract` (verbatim metrics for BPMRC `R` & `A7`), `01-title` (direction check vs. findings), `09-appendices` (bulky raw dumps to move out) |
| **3** | [05-literature-review](../skills/05-literature-review/SKILL.md) (`L1–L6`) | Block 1 (`rq_list`, `study_scope_and_context`, `is_systematic_review`), Block 2 (`source_summaries`, `prisma_details`, `organization_mode`), optional `existing_draft.literature_review` | `lit_review_audit` (`L1–L6`), `whitelisted_citation_index`, `comparative_evidence_matrix`, `discrepancy_analysis`, `bounded_coverage_gaps`, `approved_lit_review_text` | `04-introduction` (substantiates M2 overview and evidenced M3 gap strictly from closed-world whitelist), `09-appendices` (PRISMA search-string routing if review) |
| **4** | [04-introduction](../skills/04-introduction/SKILL.md) (`I1–I8`) | Block 1 (`rq_list`, `study_scope_and_context`, `topic_maturity`, `paper_structure_complexity`, `is_systematic_review`), Block 2 (`topic_and_importance`, `source_summaries`), `bounded_coverage_gaps` + `whitelisted_citation_index` from Step 3, `methodology_audit` summary (M4b) from Step 1, optional `existing_draft.introduction` | `intro_audit` (`I1–I8`), `cohesion_map` (`M1→M2→M3→M4[→M5]`), `locked_intro_rqs_and_objectives` (4a/4b/4c), `approved_intro_text` | `08-conclusion` (exact RQ list for symmetry `C1` + copy-paste check `C2`), `03-abstract` (BPMRC `B` & `P` + copy-paste check), `01-title` (Elements A/B/D alignment) |
| **5** | [08-conclusion](../skills/08-conclusion/SKILL.md) (`C1–C7`) | `locked_intro_rqs_and_objectives` + `approved_intro_text` from Step 4, Block 1 (`study_scope_and_context`), Block 3 (`study_design`), **`verified_findings_register`** from Step 2, Block 4 (`study_limitations`, `discovered_crossroads`), optional `existing_draft.conclusion` | `conclusion_audit` (`C1–C7`), `valid_evidence_boundary`, `rq_resolution_grades` (`Answered`/`Partially Answered`/`Unanswered`/`Out of Scope`), **`bounded_conclusion_summary`** (1–3 big jewels + null honesty + 6 Core Elements), `approved_conclusion_text` | `03-abstract` (bounded takeaway for BPMRC `C` + scope parity), `01-title` (verifies title does not overclaim beyond `valid_evidence_boundary`), Stage 10 |
| **6** | [03-abstract](../skills/03-abstract/SKILL.md) (`A1–A7`) | `approved_intro_text` (B/P) from Step 4, `approved_methodology_text` (M) from Step 1, **`verified_findings_register`** (R) from Step 2, **`bounded_conclusion_summary`** (C) from Step 5, Block 1 (`research_stage`), `venue_constraints` (`abstract_word_limit`, `include_graphical_abstract_note`), optional `existing_draft.abstract` | `abstract_audit` (`A1–A7`), `body_to_abstract_reconciliation_table`, `approved_abstract_text` (50–150 words, self-contained, BPMRC tenses), optional 3-panel Graphical Abstract blueprint | `02-keywords` (`source_text` for grounded extraction), `01-title` (verifies "abstract of the abstract" parity), Stage 10 |
| **7** | [01-title](../skills/01-title/SKILL.md) (`T1–T8`) | Block 1 (`rq_list`, `study_scope_and_context`, `is_systematic_review`), Block 3 (`study_design`), `methodology_audit` (Element C & Tier) from Step 1, **`verified_findings_register`** from Step 2, **`bounded_conclusion_summary`** from Step 5, `approved_abstract_text` from Step 6, `venue_constraints` (`title_word_limit`), optional `existing_draft.title` | `title_audit` (`T1–T8`), `abcd_decomposition`, `approved_title_candidates` (recommended + concise + method-foregrounded), `final_title` | `02-keywords` (Title Complementarity check `K5`), Stage 10 (`Results & Design ↔ Title`) |
| **8** | [02-keywords](../skills/02-keywords/SKILL.md) (`K1–K6`) | `approved_abstract_text` (+ `approved_methodology_text` fallback context) from Step 6 / Step 1, `final_title` from Step 7, `venue_constraints` (`keyword_count_range`, `target_database_or_venue`, `controlled_vocabulary`), optional `existing_draft.keywords` | `keywords_audit` (`K1–K6`), `item_by_item_audit_table`, `final_keywords` (5–7 grounded, deduplicated, complementary terms labeled as *suggested indexing terms* unless controlled vocab supplied) | Stage 10 / Final manuscript metadata header |
| **9** | [09-appendices](../skills/09-appendices/SKILL.md) (`X1–X8`) | `appendix_candidates_from_method` (Step 1), `raw_data_appendix_flags` (Step 2), `is_systematic_review` (Block 1), Block 4 (`supplied_supplementary_materials`), combined in-text appendix mentions from Steps 1–5 (or `existing_draft.appendix_refs_and_inventory`), `venue_constraints` (`venue_appendix_policy`) | `appendices_audit` (`X1–X8`), `necessity_verdict` (`APPENDICES_WARRANTED` / `NO_APPENDIX_REQUIRED` / `BLOCKED_BY_MISSING_ARTIFACT`), `bidirectional_cross_ref_matrix`, `approved_appendix_index` (or Broken-Reference Hold Notice) | Stage 10 (`Body ↔ Appendices` bidirectional integrity check) & Final assembled package |

### Concrete Worked Walkthrough — How Verified Findings Reach the Abstract

No raw metric may enter the Abstract directly from Block 4 without passing through `07-results` and `08-conclusion`:

1. **Raw Ingestion (Block 4 → `07-results`):** `data_tables_and_figures` and `verified_findings` (including negative, null, and trade-off rows) enter Step 2 (`07-results`) alongside `rq_design_matrix` (`N`, metric definitions, tests, baselines from `06-methodology`).
2. **Numerical Reconciliation & Separation (`07-results` Checks `R3`, `R4`, `R5`, `R6`):**
   - `R5` reconciles 100% of values across prose, tables, and figure captions—checking units, sample `N`, metric bounds, sign, and **absolute (percentage points) vs. relative (%) arithmetic**. If any discrepancy exists (without `primary_source_note`), `07-results` **HALTS** with `EVIDENCE_MISMATCH` and withholds numbers from `verified_findings_register`.
   - `R3`/`R4` separate **Element 2 pure objective findings** (Past Simple) from **Element 3 hedged commentary** (*Generalization*, *Explanation*, *Comparison*).
   - `R6` guarantees negative/null/trade-off findings are retained, emitting the locked **`verified_findings_register`**.
3. **Bounded Synthesis (`verified_findings_register` → `08-conclusion`):** Step 5 (`08-conclusion`) grades every RQ (`Answered` / `Partially Answered` / `Unanswered` / `Out of Scope` under `C1`), distills 1–3 major takeaways including negative/null outcomes (`C3`), enforces `valid_evidence_boundary` (`C7`), rejects new data (`C6`), and emits **`bounded_conclusion_summary`**.
4. **Abstract Assembly & Final Parity Gate (`03-abstract` Checks `A2`, `A3`, `A5`, `A6`, `A7`):**
   - Injects `approved_intro_text` summary into BPMRC `B` (present) and `P` (consistent present/past), and `approved_methodology_text` summary into BPMRC `M` (past).
   - Injects verified numbers **verbatim** from `verified_findings_register` into BPMRC `R` (past)—preserving pp vs. relative % precision and avoiding unsupported `"significantly"`.
   - Injects the bounded, hedged takeaway from `bounded_conclusion_summary` into BPMRC `C` (present / tentative modals under `A6`).
   - Runs **Check `A7` (Body-to-Abstract Reconciliation)** verifying 100% parity across sample size `N`, metrics, units, direction, and scope.
   - Verifies **self-containment (`A3`)** (zero citations, figure/table refs, or undefined acronyms) and trims to **`50–150` words (`A2`)** using compression order *(generic background → filler → method detail)* without dropping key findings or scope qualifiers.
   - **Halt Condition:** If `07-results` flagged any unresolved numerical conflict (`EVIDENCE_MISMATCH`) or missing mandatory finding for `research_stage = completed_empirical` (`NEEDS_MORE_INFO`), `03-abstract` **MUST HALT**, refuse to write placeholder or partial metrics, and propagate the blocking status upward.

---

## 4. Cross-Section Consistency Review & Selective Re-Run Loop

### Stage 10 — Cross-Section Consistency Audit (Verification Matrix)

After Steps 1–9 complete (or after Mode B maps and audits an existing draft), run **Stage 10** across all **6 required consistency anchors** plus the **7th bonus appendix integrity anchor**:

| Anchor # | Consistency Pair | Exact Verification Criteria | Failure Status & Severity |
| :---: | :--- | :--- | :--- |
| **S10-1** | `RQ ↔ Methodology` | Every RQ in `locked_intro_rqs_and_objectives` maps 1-to-1 to a compatible design tier, variable set, and analysis method in `06-methodology` (`M1`). Zero causal RQs paired with correlational/observational designs. | `EVIDENCE_MISMATCH` (Tier 2) or `NEEDS_MORE_INFO` (Tier 3 if analysis omitted) |
| **S10-2** | `RQ ↔ Results` | Every RQ is explicitly addressed in `07-results` (`R1`) with matching metric definitions, or transparently flagged `UNADDRESSED` if raw data is missing. Zero orphaned or silently dropped RQs. | `NEEDS_MORE_INFO` (if data absent) or `EVIDENCE_MISMATCH` (if draft claims answered without data) |
| **S10-3** | `Methodology ↔ Results` | Sample sizes `N`, subgroup sums, dataset identity, baseline names, static/prompt configs, units, and statistical tests reported in `07-results` match `06-methodology` verbatim. | `EVIDENCE_MISMATCH` (Tier 1/2) |
| **S10-4** | `Results ↔ Conclusion` | Every takeaway, negative/null outcome, and RQ grade in `08-conclusion` matches `verified_findings_register` verbatim (`C1`, `C3`, `C6`, `C7`). Zero brand-new numbers, suppressed null results, or scope overclaims. | `EVIDENCE_MISMATCH` (Tier 1/2) |
| **S10-5** | `Results & Design ↔ Title` | Final title verb strength matches `study_design` Tier (1/2/3) and actual findings (`T6`); Element D stays within `valid_evidence_boundary`; PRISMA label included iff `is_systematic_review = true` (`T7`). | `EVIDENCE_MISMATCH` (Tier 2) |
| **S10-6** | `Body (RQ + Method + Results + Conclusion) ↔ Abstract` | 100% parity across `N`, metrics, signs, pp vs. relative %, significance claims, negative/null honesty, claim strength, and scope (`A7`). Abstract remains self-contained (`A3`) and within 50–150 words (`A2`). | `EVIDENCE_MISMATCH` (Tier 1/2) or `NEEDS_MORE_INFO` (if findings removed) |
| **S10-7** *(Bonus)* | `Body ↔ Appendices` | Bidirectional 1-to-1 reference integrity (`X5`, `X6`), exact sequential order (`X4`), technical notation/size/param parity, and zero exposed PII/secrets (`X8`). | `EVIDENCE_MISMATCH` (broken ref / PII / mismatch) or `WARN` (orphaned appendix) |

### Selective Re-Run & Dependency Invalidation Protocol

When Stage 10 flags an inconsistency—or when an upstream input block or artifact is added, edited, or deleted—the orchestrator **MUST NOT** patch prose ad hoc or invent substitute values. Instead, invalidate and **re-run only the affected skill(s)** in exact topological order, preserving all unaffected skills unchanged:

| Upstream Change / Stage-10 Trigger | Skills Invalidated & Re-Run (Strict Topological Order) | Unaffected Skills (Preserved Unchanged) | Halt / Escalation Rule |
| :--- | :--- | :--- | :--- |
| **Block 1 change** (`rq_list`, `study_scope_and_context`, `research_stage`, `is_systematic_review`) | `06-methodology` → `07-results` → `05-literature-review` → `04-introduction` → `08-conclusion` → `03-abstract` → `01-title` → `02-keywords` → `09-appendices` → Stage 10 | None (scope/stage/RQ change affects entire contract) | Halt immediately if core RQs or scope become ambiguous (`NEEDS_MORE_INFO`). |
| **Block 2 change** (`source_summaries`, `prisma_details`) | `05-literature-review` → `04-introduction` (if M2/M3 gap shifts) → `06-methodology` & `09-appendices` (only if `is_systematic_review = true`) → `03-abstract` (only if B/P shifts) → Stage 10 | `07-results`, `08-conclusion`, `01-title`, `02-keywords` (unless framing changes) | Never cite removed source keys anywhere downstream. |
| **Block 3 change** (`study_design`, `domain_type`, `methodology` params, `N`, baselines, tests, versions) | `06-methodology` → `07-results` (if `N`/metrics/tests shift) → `04-introduction` (if M4b shifts) → `08-conclusion` (if boundary/limitations shift) → `03-abstract` (M/R/C) → `01-title` (if Element C/Tier shifts) → `02-keywords` (only if method term shifts) → `09-appendices` (if configs/prompts shift) → Stage 10 | `05-literature-review` | Halt on missing `study_design` or replication parameter (`NEEDS_MORE_INFO`). |
| **Block 4 change** (result updated, **finding deleted**, or table/figure conflict) | `07-results` → `08-conclusion` → `03-abstract` → `01-title` *(verify/tighten if claim/scope relied on deleted finding)* → `02-keywords` *(re-check only if keyword referenced deleted concept)* → `09-appendices` *(re-check only if deleted finding removed a supplementary table/ref)* → Stage 10 | `06-methodology` *(protocol unchanged; annotate RQ data status)*, `05-literature-review`, `04-introduction` *(keep original RQ honest; never silently erase an RQ just to hide missing data!)* | **Zero Fabrication:** if deletion leaves an RQ unanswered, mark `UNADDRESSED` / `Unanswered` (`NEEDS_MORE_INFO`). If raw table vs. prose conflict remains, halt with `EVIDENCE_MISMATCH`. |
| **Title or Keywords defect** (`S10-5` / `K1–K6` only) | `01-title` → `02-keywords` (if title changed, re-check `K5`) → Stage 10 | `06`, `07`, `05`, `04`, `08`, `03`, `09` | Max 2 passes. |
| **Appendix / Cross-Ref defect** (`S10-7` / `X1–X8` only) | `09-appendices` (+ in-text pointer check in the owning body section only) → Stage 10 | All unrelated skills | Never fabricate a missing artifact; offer *supply real artifact* or *remove in-text reference*. |

**Iteration Cap & Raw-Input Conflict Escalation:**
- Cap automatic selective re-run cycles at **2 passes** total.
- If a Stage-10 contradiction originates inside the user's raw input blocks (e.g., two conflicting numbers in Block 4 without `primary_source_note`, a causal RQ over an observational dataset, or a broken appendix reference), **STOP after logging Pass 1**, set Overall Status to **`EVIDENCE_MISMATCH`**, and request authoritative user clarification—do **not** loop infinitely or guess.

---

## 5. Output Format & Anti-Hallucination Guardrails

### Standardized Master Output Template

Use these exact top-level sections when delivering a Master Orchestrator run (Mode A or Mode B):

```markdown
### Overall Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`
<!-- Strict precedence: EVIDENCE_MISMATCH > NEEDS_MORE_INFO > COMPLETE -->

### Pre-Flight Input Gate
| Input Block | Status (`PASS` / `INCOMPLETE` / `CONFLICT` / `N/A`) | Notes / Halted Skills |
| :--- | :--- | :--- |
| Block 1 — Research Questions | ... | ... |
| Block 2 — Sources | ... | ... |
| Block 3 — Methodology | ... | ... |
| Block 4 — Data & Results | ... | ... |
| Optional Block — Existing Draft & Venue Constraints | ... | ... |

### 9-Skill Execution Log Table
<!-- Exactly 9 rows in topological writing order: 06 -> 07 -> 05 -> 04 -> 08 -> 03 -> 01 -> 02 -> 09 -->
| Step | Skill Name | Input Passed | Output Produced |
| :-: | :--- | :--- | :--- |
| 1 | `06-methodology` | ... | ... |
| 2 | `07-results` | ... | ... |
| 3 | `05-literature-review` | ... | ... |
| 4 | `04-introduction` | ... | ... |
| 5 | `08-conclusion` | ... | ... |
| 6 | `03-abstract` | ... | ... |
| 7 | `01-title` | ... | ... |
| 8 | `02-keywords` | ... | ... |
| 9 | `09-appendices` | ... | ... |

### Stage-10 Cross-Section Consistency Matrix
| Anchor # | Consistency Pair | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Evidence Basis / Discrepancy |
| :---: | :--- | :---: | :--- |
| S10-1 | `RQ ↔ Methodology` | ... | ... |
| S10-2 | `RQ ↔ Results` | ... | ... |
| S10-3 | `Methodology ↔ Results` | ... | ... |
| S10-4 | `Results ↔ Conclusion` | ... | ... |
| S10-5 | `Results & Design ↔ Title` | ... | ... |
| S10-6 | `Body ↔ Abstract` | ... | ... |
| S10-7 | `Body ↔ Appendices` | ... | ... |

### Selective Re-Run Log
- **Re-Run Trigger:** `None (baseline clean)` | `<exact changed input / failed anchor>`
- **Pass Count:** `<0 / 1 / 2>` (max 2)
- **Skills Re-Run:** `<list in topological order or None>`
- **Skills Preserved Unchanged:** `<list or None>`
- **Before → After Delta:** `<concise factual delta or N/A>`

### Missing Information Requests
- **Blocking Missing Inputs:** `<numbered questions tied to block/skill IDs, or None.>`
- **Optional Metadata Enrichment:** `<optional non-blocking items, or None.>`

### Assembled / Audited Output
<Mode A: Cohesive manuscript sections assembled in reading order (Title, Keywords, Abstract, Introduction, Literature Review, Methodology, Results, Conclusion, Appendices) with zero held placeholders invented.
Mode B: Prioritized fix list ordered by the 5-tier Severity Priority Tiering, referencing exact Check IDs (`T1–X8`), plus bounded revised text strictly for verified sections.
If Overall Status is `NEEDS_MORE_INFO` or `EVIDENCE_MISMATCH`: explicitly withhold conflicted/missing claims and state the exact verification action required.>
```

### Status Precedence & Anti-Hallucination Guardrails

1. **Deterministic Status Precedence:**
   - **`EVIDENCE_MISMATCH` > `NEEDS_MORE_INFO` > `COMPLETE`.** Any active unsupported claim, conflicting number, fabricated citation, scope overgeneralization, broken appendix reference, or PII/secret exposure forces `EVIDENCE_MISMATCH` (even if optional or blocking inputs are also missing—still list all missing items under `Missing Information Requests`).
2. **Closed-World Provenance (Zero Fabrication):** Never invent external papers, authors, years, venues, DOIs, sample sizes, metrics, p-values, confidence intervals, hyperparameters, random seeds, split ratios, prompts, questionnaires, PRISMA queries, or replacement findings.
3. **Finding-Removal Honesty:** When a finding, row, or metric is deleted or marked unavailable, propagate the removal downward through the dependency table and downgrade affected RQs to `Unanswered` / `UNADDRESSED` (`NEEDS_MORE_INFO`)—never fill the gap with estimated, interpolated, or synthetic replacement numbers, and never silently delete the RQ from `04-introduction`.
4. **No Silent Conflict Picking:** When two input values conflict (e.g., prose vs. table, or abstract vs. body), halt with `EVIDENCE_MISMATCH` unless `primary_source_note` unambiguously declares one authoritative.
5. **No Uninspected-Source Claims & Confidentiality Guardrail:** Never claim to have read an unprovided full text, visually inspected an unsupplied plot/axis scale, or validated an unprovided proof. Enforce `09-appendices` Check `X8` across the whole package—flag any PII, credentials, tokens, or unlicensed/restricted datasets without demanding unsafe public release.
6. **False-Positive Prevention:** If an existing draft already passes all checks (`T1–X8` and `S10-1` to `S10-7`), preserve it unchanged and never elevate stylistic preferences to `FAIL` or `EVIDENCE_MISMATCH`. Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*
