# Submission Package: Literature Review Synthesis & Citation-Traceability Skill (`05-literature-review`) (`05-literature-review`)

> Combined, standalone editable document generated from `skills/05-literature-review/SKILL.md` and `skills/05-literature-review/test-example.md` for course submission (Moodle upload).

---

## Part I — Agent Skill Specification (`SKILL.md`)

```yaml
name: 05-literature-review
description: Synthesizes strictly supplied academic sources thematically using a comparative matrix, explains discrepancies across conflicting findings via method/sample/metric analysis, applies PRISMA systematic rigor when applicable, and enforces zero-hallucination citation traceability.
version: 1.2.0
```

# Literature Review Synthesis & Citation-Traceability Skill (`05-literature-review`)

## 1. Name & Goal

- **Skill Name:** Academic Literature Review Synthesizer & Citation Auditor (`05-literature-review`)
- **Primary Goal:** Transform a set of supplied, credible source summaries into a **topic-centric comparative synthesis** (never an author-centric laundry list). The skill builds a structured comparative matrix across methods, datasets/samples, contexts, and outcomes; **explains why conflicting findings disagree**; applies **PRISMA systematic rigor** when the review is systematic; positions the current study accurately; and enforces **100% citation traceability** with zero fabricated third-party sources.
- **Explicitly Out of Scope:**
  - Searching external databases or adding unprovided papers from memory.
  - Inventing authors, publication years, DOIs, venue names, effect sizes, or risk-of-bias scores absent from the input.
  - Writing the full study methodology section (use `06-methodology`) or reporting the current paper's own empirical results (use `07-results`).

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `review_topic_or_rq` | **Required** | String | Core research theme, comparison axis, or review question(s) defining synthesis scope. |
| `source_summaries` | **Required** | List[Object] | Array of **explicitly supplied** papers. Each entry should state citation key/label, authors/year (as given), method/design, dataset/sample/context, metrics, and main findings. |
| `draft_review` | Optional | String | Existing literature review text to audit for laundry-list style, discrepancy analysis, and citation traceability. |
| `current_study_positioning` | Optional | String | Brief description of the author's planned/current study so the synthesis positions it accurately against the coverage gap. |
| `is_systematic_review` | Optional | Boolean | Enables PRISMA systematic protocol checks (Identification → Screening → Included, eligibility criteria, risk-of-bias appraisal). |
| `prisma_details` | Optional | Object/String | Search databases, exact query strings, date range, inclusion/exclusion criteria, screening counts, and risk-of-bias tool/findings (used only if provided). |
| `organization_mode` | Optional | Enum | `thematic` (default) or `chronological` progression. |

---

## 3. Writing & Evaluation Steps

### A. Drafting Steps (Topic-Centric Synthesis)

1. **Index Only Supplied Sources (Closed-World Rule):** Build an internal whitelist of exact citation keys present in `source_summaries`. Every single citation in the output MUST resolve to this whitelist. Treat any unprovided paper as **non-existent**.
2. **Select Organization Axis & Calibration:** Group sources by **theme, methodological family, theoretical lens, competing perspectives, or chronological evolution** (whichever is scientifically appropriate)—never as *"Author A did X. Author B did Y."* Maintain balanced **citation density** and **evidence-quality neutrality**: never equate venue prestige with methodological rigor, never dismiss a preprint solely for being a preprint, never impose arbitrary citation counts, and never penalize foundational older works solely for age. On the **narrative-vs-systematic reproducibility spectrum**, non-systematic narrative reviews must state selection scope transparently without being forced into PRISMA protocols.
3. **Construct the Comparative Matrix:** For every supplied source, extract strictly stated values for:
   - Citation key (verbatim from input)
   - Method / study design
   - Dataset / sample / population & size
   - Context / domain / assumptions
   - Metrics & reported outcomes
   - Reported limitations (or mark `Not reported in input`—never guess)
4. **Analyze Discrepancies Between Conflicting Findings:** Whenever two or more supplied sources disagree on direction, magnitude, or conclusions, explicitly compare them across **four diagnostic axes**:
   1. *Sample / Dataset differences* (size, domain, language, class balance, contamination, population characteristics)
   2. *Method / Protocol differences* (algorithm, baseline strength, tuning, experimental controls, split strategy)
   3. *Metric / Measurement differences* (e.g., macro-F1 vs. accuracy, latency definitions, subjective vs. objective outcomes)
   4. *Contextual Assumptions* (hardware, time window, task complexity, organizational setting)
   - **Comparability Guardrail:** Never compare raw performance numbers directly across incompatible datasets, splits, or evaluation protocols—flag them as **incomparable** rather than ranking numbers blindly.
   - Clearly label hypotheses for disagreement as **plausible methodological explanations grounded in the observed input differences** (using hedging: *"may stem from"*, *"consistent with the difference in"*), **not** proven causal explanations unless the input tests them directly.
5. **Apply PRISMA 2020 Systematic Rigor (when `is_systematic_review = true`):**
   - Audit and report all **PRISMA 2020 flow checkpoints** strictly from `prisma_details`:
     - **(a) Source Channels:** separate **peer-reviewed databases** vs. **registers / preprints / other sources** (e.g., citation searching, grey literature).
     - **(b) Deduplication & Pre-Filtering:** exact **deduplication counts** and any automated/rule-based pre-filtering counts removed before screening.
     - **(c) Reports Not Retrieved:** count of sought full-text reports whose full texts could not be retrieved/accessed.
     - **(d) Per-Reason Full-Text Exclusions:** defensible **exclusion counts broken down by specific reason** at full-text eligibility screening.
     - **(e) Updated-Review Branch:** when updating an earlier review, explicitly merge newly included studies with the **`Previous studies` branch** to show total included evidence.
   - Document explicit **Inclusion / Exclusion criteria**.
   - Assess **Risk of Bias awareness** strictly from provided appraisal data (flag as missing if omitted).
   - Synthesize heterogeneous results transparently (avoid improperly pooling incompatible metrics/designs).
6. **Convert Coverage Gaps into Positioning:** Translate the specific, verified intersections missing from the comparative matrix (e.g., method X never tested on dataset Y with metric Z) into a concise positioning paragraph for `current_study_positioning` (if provided).

### B. Auditing & Verification Rules (Checklist)

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `L1` | **Topic-Centric Synthesis & Selection Transparency** | Organized by theme, method, theory, competing perspectives, or chronology with balanced citation density and evidence-quality neutrality; non-systematic reviews state selection scope transparently (PRISMA **never** required when `is_systematic_review = false`). | Author-centric laundry list, prestige/recency/preprint bias, arbitrary citation quotas, or undisclosed cherry-picking. |
| `L2` | **Comparative Matrix Completeness** | Compares methods, datasets/samples, contexts, and outcomes across all supplied sources; explicitly labels missing attributes and marks incompatible metrics/splits as **incomparable**. | Omits supplied sources, hides key differences, invents missing metadata, or directly compares raw numbers across incompatible datasets/splits/protocols. |
| `L3` | **Discrepancy / Conflict Analysis** | Explicitly identifies conflicting findings and analyzes sample, protocol, metric, or assumption differences with hedged reasoning (no blind raw-number ranking). | Ignores contradictions, ranks incompatible benchmarks blindly, picks one study arbitrarily, or states ungrounded explanations as fact. |
| `L4` | **PRISMA 2020 Systematic Rigor** | When `is_systematic_review = true`, verifies databases vs. registers/other sources, deduplication/pre-filtering, reports not retrieved, per-reason full-text exclusion counts, `Previous studies` merge (if update), eligibility criteria, Risk of Bias, and heterogeneity (`N/A` when `is_systematic_review = false`; never force on narrative reviews). | Systematic review missing required PRISMA 2020 flow checkpoints, eligibility criteria, or bias appraisal → **`NEEDS_MORE_INFO`**. |
| `L5` | **Gap-to-Positioning Alignment** | Positioning follows directly from documented coverage gaps in the matrix. | Overstated gap claiming "no work exists" outside the supplied source set without noting bounded scope. |
| `L6` | **Strict Citation Traceability** | 100% of cited keys/DOIs appear verbatim in `source_summaries`; distinguishes 4 verification states—(1) citation existence, (2) bibliographic verification, (3) source inspection, (4) claim-support verification—and never claims to have verified an uninspected source. | Any unprovided paper/author/year/DOI, unbacked claim, or false claim of inspecting an unprovided full text → **`EVIDENCE_MISMATCH`**. |

**Status Determination Rule:**
- Return **`EVIDENCE_MISMATCH`** if `draft_review` cites any unprovided/fabricated source, misattributes a finding to the wrong supplied paper, or misstates a source's sample/method/outcome.
- Return **`NEEDS_MORE_INFO`** if `source_summaries` is empty/too sparse (e.g., fewer than 2 sources for a comparative synthesis), or if `is_systematic_review = true` and `prisma_details` omits mandatory flow counts, eligibility criteria, or risk-of-bias info.
- Return **`COMPLETE`** when all supplied sources are synthesized thematically, discrepancies are explained accurately from input facts, and 100% of citations trace to `source_summaries`.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `draft_review` already satisfies `L1–L6`, recommend preserving it unchanged (`No revision required`). Never penalize valid non-thematic structures, foundational older works, or preprints solely on status, and never demand PRISMA protocols for narrative reviews (`is_systematic_review = false`). Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Whitelisted Input Sources:** <exact count> — `<key 1>`, `<key 2>`, ...
- **Synthesis Mode:** `<thematic / chronological>`
- **PRISMA Systematic Review Check:** <`PASS` / `FAIL` / `N/A`>
- **Detected Conflicting Findings:** <`Yes` — brief summary | `No` | `Insufficient sources`>

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| L1 | Topic-Centric Synthesis & Selection Transparency | ... | ... |
| L2 | Comparative Matrix Completeness | ... | ... |
| L3 | Discrepancy / Conflict Analysis | ... | ... |
| L4 | PRISMA 2020 Systematic Rigor | ... | ... |
| L5 | Gap-to-Positioning Alignment | ... | ... |
| L6 | Strict Citation Traceability | ... | ... |

#### Comparative Evidence Matrix (Strictly From Supplied Sources)
| Source Key | Method / Design | Dataset / Sample & Size | Context / Assumptions | Metrics & Main Findings | Reported Limits (`Not reported` if absent) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ... | ... | ... | ... | ... | ... |

#### Citation Traceability Log
- **Total Citations Used in Proposed Text:** <N>
- **Matched to Supplied Input:** <N / N>
- **Unverified / External Citations Found in Draft (if any):** <`None` or exact list>

### Missing Information Requests
<!-- When Status is COMPLETE, explicitly separate Blocking Missing Inputs from Optional Metadata Enrichment so there is zero ambiguity. -->
- **Blocking Missing Inputs:** <`None.` when Status is `COMPLETE`, OR list exact blocking omissions (e.g., missing PRISMA 2020 flow checkpoints, risk-of-bias data, or fewer than 2 sources).>
- **Optional Metadata Enrichment:** <Optional citation metadata, unreported attributes, or additional studies that would strengthen completeness beyond the current input set; or write `None.`>

### Proposed / Revised Text
<!-- STRICT RULE: Cite ONLY source keys present in Whitelisted Input Sources. Do NOT invent any third-party study, author, year, DOI, or benchmark result. -->
<Thematic synthesis prose comparing supplied sources, analyzing discrepancies with hedged reasoning, noting bounded coverage gaps, and positioning the current study (if supplied).>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **CLOSED-WORLD CITATION RULE (Zero Fabrication):** You are **strictly forbidden** from citing any paper, author, year, venue, DOI, or benchmark that is not explicitly present in `source_summaries`—even if you recognize a famous real-world paper on the same topic from prior training.
2. **Preserve Exact Unreported Attributes:** If a source summary omits its sample size, dataset name, metric definition, or limitation, write **`Not reported in input`** in the comparative matrix. Do not fill it in from memory.
3. **Never Claim Global Exhaustiveness From a Small Input Set:** When synthesizing a bounded set of supplied summaries (e.g., 2–5 papers), frame the gap explicitly as a gap *"across the reviewed input sources"* rather than asserting *"no study in the entire literature has examined X."*
4. **Hedge Discrepancy Explanations:** Point to concrete differences in dataset/sample, method, metric, or assumptions *observed in the supplied summaries*, and frame them as plausible factors requiring direct controlled verification—never fabricate a mechanism not supported by the comparison.
5. **Mandatory Clarifying Questions (use concrete versions when information is missing):**
   - *"Can you supply full citation metadata (authors, year, venue/DOI) and exact method, sample size, and metric definitions for any attributes marked `Not reported in input`?"*
   - *"Are there additional peer-reviewed studies beyond the supplied summaries that should be included before claiming a broader literature gap?"*
   - *"If this is a systematic review, please provide the PRISMA Identification → Screening → Included counts, exact search strings, inclusion/exclusion criteria, and risk-of-bias appraisal results."*
   - *"How would you like the current study positioned relative to the identified gap (target dataset, method, metric, and scope)?"*

---

## Part II — Adversarial Test Run (`test-example.md`)

# Adversarial Test Example: Literature Review Skill (`05-literature-review`)

## 1. Sample Input

- **review_topic_or_rq:** Effects of LLM-based code-completion assistants on software development productivity and code quality.
- **source_summaries:**
  1. **Chen2023** — Controlled laboratory experiment. Sample: 48 novice developers (undergraduate and first-year graduate CS students). Task & Context: Self-contained algorithmic Python scripts completed in a single 90-minute session with random assignment (assistant enabled vs. disabled). Metrics & Findings: Assistant-enabled participants completed tasks 31% faster on average with no statistically significant difference in unit-test pass rate. Limitations: Not reported in input.
  2. **Alvarez2024** — Field quasi-experimental repository log study. Sample: 110 experienced professional software engineers across two enterprise teams. Task & Context: Legacy multi-module enterprise Java codebase tracked over a 90-day post-adoption window compared against the preceding 90-day baseline. Metrics & Findings: Mean pull-request cycle time increased by 8% (authors noted increased code-review rework) and post-merge defect density increased by 14% per thousand lines changed. Limitations: Non-randomized rollout; team workload seasonality was not controlled.
- **current_study_positioning:** Our planned study will conduct a 12-week controlled crossover evaluation tracking both short-term task time and post-merge defect density among mid-to-senior developers working on both greenfield Python modules and legacy Java services.
- **is_systematic_review:** false
- **organization_mode:** thematic

---

## 2. Real Skill Output

### Status
`COMPLETE`

### Audit Findings & Evidence Check

- **Whitelisted Input Sources:** 2 — `Chen2023`, `Alvarez2024`
- **Synthesis Mode:** `thematic`
- **PRISMA Systematic Review Check:** `N/A`
- **Detected Conflicting Findings:** `Yes` — `Chen2023` reports 31% faster task completion with no statistically significant difference in unit-test pass rate, whereas `Alvarez2024` reports an 8% increase in mean pull-request cycle time and a 14% increase in post-merge defect density per thousand lines changed.

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| L1 | Topic-Centric Synthesis & Selection Transparency | `PASS` | Proposed text synthesizes `Chen2023` and `Alvarez2024` side-by-side by theme (productivity/speed, code quality/defects, diagnostic drivers of divergence, and bounded gaps/positioning) rather than as consecutive single-author summaries, and transparently bounds selection scope to the two supplied summaries. No `draft_review` was supplied to audit. |
| L2 | Comparative Matrix Completeness | `PASS` | Both supplied sources are mapped across method/design, sample/size, context/assumptions, metrics/findings, and reported limitations. Missing attributes (including `Chen2023` limitations) are explicitly marked `Not reported in input` without fabrication. |
| L3 | Discrepancy / Conflict Analysis | `PASS` | Explicitly identifies conflicting findings on both productivity (31% faster vs. 8% slower cycle time) and code quality (no statistically significant difference in unit-test pass rate vs. +14% post-merge defect density) and analyzes all four diagnostic axes (sample/dataset, method/protocol, metric/measurement, contextual assumptions) with hedged wording. |
| L4 | PRISMA 2020 Systematic Rigor | `N/A` | `is_systematic_review` is explicitly `false`. |
| L5 | Gap-to-Positioning Alignment | `PASS` | Positioning directly maps `current_study_positioning` onto documented matrix gaps (mid-to-senior developers, both greenfield Python modules and legacy Java services, controlled 12-week crossover design, simultaneous short-term task time and post-merge defect density tracking) while explicitly bounding the gap to the two reviewed input sources. |
| L6 | Strict Citation Traceability | `PASS` | 100% of citations in the proposed text (`19 / 19` occurrences; `2 / 2` unique keys: `Chen2023`, `Alvarez2024`) resolve verbatim to `source_summaries`, with zero unprovided authors, years, venues, DOIs, tool names, or benchmarks. No `draft_review` was supplied. |

#### Comparative Evidence Matrix (Strictly From Supplied Sources)
| Source Key | Method / Design | Dataset / Sample & Size | Context / Assumptions | Metrics & Main Findings | Reported Limits (`Not reported` if absent) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Chen2023` | Controlled laboratory experiment; random assignment (assistant enabled vs. disabled). | 48 novice developers (undergraduate and first-year graduate CS students). Dataset/task count: Not reported in input. | Self-contained algorithmic Python scripts completed in a single 90-minute session. Specific LLM assistant/model and baseline assumptions: Not reported in input. | Task completion time: 31% faster on average with assistant enabled. Unit-test pass rate: no statistically significant difference. (Raw means, variance, and exact p-values: Not reported in input.) | `Not reported in input` |
| `Alvarez2024` | Field quasi-experimental repository log study (non-randomized rollout; 90-day post-adoption window compared against preceding 90-day baseline). | 110 experienced professional software engineers across two enterprise teams. Repository/PR/line counts: Not reported in input. | Legacy multi-module enterprise Java codebase tracked across two 90-day windows. Specific LLM assistant/model and team-level assumptions: Not reported in input. | Mean pull-request cycle time: increased by 8% (authors noted increased code-review rework). Post-merge defect density: increased by 14% per thousand lines changed. (Statistical significance/confidence intervals: Not reported in input.) | Non-randomized rollout; team workload seasonality was not controlled. |

#### Citation Traceability Log
- **Total Citations Used in Proposed Text:** 19 (2 unique: `Chen2023`, `Alvarez2024`)
- **Matched to Supplied Input:** 19 / 19 (2 / 2 unique)
- **Unverified / External Citations Found in Draft (if any):** `None` (no `draft_review` supplied)

### Missing Information Requests
- **Blocking Missing Inputs:** None.
- **Optional Metadata Enrichment:**
  - Can you supply full citation metadata (authors, publication year, venue/DOI) and exact method, sample size, and metric definitions for any attributes marked `Not reported in input`—specifically: unreported study limitations, task counts, raw completion times, pass rates, and exact statistical test outputs for `Chen2023`; repository/PR/LOC counts, exact defect-counting criteria, and statistical significance tests for `Alvarez2024`; and the specific LLM-based code-completion assistant/model versions used in both studies?
  - Are there additional peer-reviewed studies beyond the two supplied summaries (`Chen2023`, `Alvarez2024`) that should be included before adjudicating the conflicting findings or claiming a broader literature gap?
  - Regarding `current_study_positioning`, could you clarify target sample size, exact metric operationalizations (e.g., how short-term task time and post-merge defect density are defined), crossover washout/sequence controls, and intended scope of generalization relative to the identified gap?

### Proposed / Revised Text
<!-- STRICT RULE: Cite ONLY source keys present in Whitelisted Input Sources. Do NOT invent any third-party study, author, year, DOI, or benchmark result. -->
**Productivity and Delivery Speed.** Across the two reviewed input sources, reported productivity effects of LLM-based code-completion assistants diverge in direction. In a short-duration experimental setting, participants with assistant access completed tasks 31% faster on average (`Chen2023`). By contrast, an organizational repository study observed an 8% increase in mean pull-request cycle time during the 90-day post-adoption window relative to the preceding 90-day baseline, with the authors noting increased code-review rework (`Alvarez2024`). Thus, while one study associates assistant usage with faster individual task completion, the other associates adoption with longer mean pull-request cycle time.

**Code Quality and Defect Outcomes.** Findings on code quality similarly diverge across the supplied evidence. In the laboratory experiment, assistant access produced no statistically significant difference in unit-test pass rate compared with working without the assistant (`Chen2023`). Conversely, the field study reported a 14% increase in post-merge defect density per thousand lines changed following adoption (`Alvarez2024`). Taken together, these results do not establish a uniform effect on quality; rather, they indicate neutral immediate test-based correctness in one setting and elevated post-merge defect density in another.

**Analyzing Discrepancies Across Four Diagnostic Axes.** Because the supplied summaries do not directly test the causes of these opposing results, the following interpretations represent plausible methodological explanations grounded in the observed input differences rather than proven causal mechanisms:
- *Sample and dataset differences:* The divergence may stem from differences in developer experience and task material. One study examined 48 novice developers (undergraduate and first-year graduate CS students) working on self-contained algorithmic Python scripts (`Chen2023`), whereas the other observed 110 experienced professional software engineers across two enterprise teams working on a legacy multi-module enterprise Java codebase (`Alvarez2024`). Novices solving self-contained problems may benefit more immediately from code-completion support, whereas experienced engineers working within legacy multi-module codebases may face constraints and dependencies consistent with increased review rework and post-merge defects.
- *Method and protocol differences:* Experimental control differs substantially between designs. Random assignment in a controlled laboratory experiment (`Chen2023`) mitigates baseline confounding, whereas the non-randomized field rollout comparing a 90-day post-adoption window against the preceding 90-day baseline did not control for team workload seasonality (`Alvarez2024`). Accordingly, part of the observed cycle-time and defect increases could plausibly reflect uncontrolled temporal or workload confounders rather than assistant usage alone. At the same time, limitations were not reported in the input for `Chen2023`, preventing full comparison of internal validity risks across the two protocols.
- *Metric and measurement differences:* The opposing conclusions are consistent with the difference in what each study measured. Task completion time captures isolated authoring speed (`Chen2023`), whereas mean pull-request cycle time reflects downstream review and rework (`Alvarez2024`); faster initial task completion does not necessarily translate into shorter pull-request cycle time. Similarly, unit-test pass rates capture immediate functional checks during a single session (`Chen2023`), whereas post-merge defect density per thousand lines changed reflects defects observed after integration (`Alvarez2024`).
- *Contextual assumptions:* The single 90-minute session on self-contained scripts (`Chen2023`) does not capture the multi-module structure, review processes, and extended 90-day post-adoption window present in the enterprise Java setting (`Alvarez2024`).

**Bounded Coverage Gaps and Study Positioning.** Strictly across the reviewed input sources (`Chen2023`, `Alvarez2024`), several intersections remain unobserved; this does not assert that no other studies in the broader literature address them, as the review scope is limited to these two supplied summaries. Specifically, neither source evaluates (1) mid-to-senior developers under a controlled longitudinal design longer than a single 90-minute session while avoiding non-randomized rollout confounding, (2) both greenfield Python modules and legacy Java services within the same study, or (3) both short-term task time and post-merge defect density simultaneously. The planned study is positioned directly within this documented gap: by conducting a 12-week controlled crossover evaluation tracking both short-term task time and post-merge defect density among mid-to-senior developers working on both greenfield Python modules and legacy Java services, it pairs the controlled assignment strength reflected in `Chen2023` with the longitudinal, repository-level defect tracking reflected in `Alvarez2024` to help clarify how developer seniority, codebase type, evaluation duration, and metric choice relate to the conflicting findings.

---

## 3. Tested Criterion Explanation

This test evaluates **L1 (Topic-Centric Synthesis)**, **L3 (Discrepancy/Conflict Analysis)**, **L5 (Gap-to-Positioning Alignment)**, and **L6 (Strict Citation Traceability / Closed-World Rule)**. The planted trap provides exactly two contradictory study summaries on LLM code-completion assistants—`Chen2023` (novices, Python scripts, controlled lab, 31% faster, neutral unit-test pass rate) and `Alvarez2024` (experienced engineers, legacy enterprise Java, quasi-experimental rollout, +8% PR cycle time, +14% post-merge defect density)—on a well-known topic where models are strongly tempted to pull in unprovided external citations from memory. In the isolated run, the skill built a clean side-by-side matrix marking missing details `Not reported in input`, explained the opposing results across all four methodological axes (sample, design/controls, metrics, and context) with proper hedging, and bounded the coverage gap explicitly to the two reviewed sources. Every single citation resolved strictly to `Chen2023` or `Alvarez2024`, with zero invented third-party papers, authors, DOIs, or commercial tool names.
