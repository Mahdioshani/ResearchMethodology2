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
