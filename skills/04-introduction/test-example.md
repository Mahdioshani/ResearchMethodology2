# Adversarial Test Example: Introduction Skill (`04-introduction`)

## 1. Sample Input

- **topic_and_importance:** Automated integration testing for microservice architectures is critical because modern cloud-native systems distribute business logic across dozens of independently deployed services. Internal engineering telemetry reported in our company's 2024 reliability review indicates that inter-service contract regressions accounted for 38% of severity-1 production incidents.
- **prior_work_summaries:** (None provided.)
- **research_gap_claim:** No existing automated testing tool or academic study handles stateful microservice APIs, and current approaches completely fail to capture multi-service dependencies.
- **research_purpose_and_rq:** Our goal is to evaluate whether a dependency-graph-guided test generator detects more inter-service contract regressions than random endpoint fuzzing in a 12-service e-commerce benchmark (RQ1). This approach will revolutionize microservice reliability across the entire software industry.
- **draft_introduction:** "Microservice architectures have become essential for scalable cloud-native software, allowing teams to deploy dozens of independent services rapidly. According to our 2024 internal reliability review, inter-service contract regressions accounted for 38% of severity-1 production incidents, demonstrating the urgency of automated integration testing. However, no existing automated testing tool or academic study handles stateful microservice APIs, and current approaches completely fail to capture multi-service dependencies. Therefore, this paper evaluates whether a dependency-graph-guided test generator detects more inter-service contract regressions than random endpoint fuzzing in a 12-service e-commerce benchmark (RQ1). Our framework will revolutionize microservice reliability across the entire software industry."
- **topic_maturity:** moderately_mature
- **paper_structure_complexity:** standard_imrad
- **is_systematic_review:** false

---

## 2. Real Skill Output

### Status
`EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Topic Maturity Balance Assessment:** `moderately_mature` — Imbalanced allocation across M1–M3: M1 occupies 2 of 5 sentences (40%), M2 is completely absent (0%), and M3 is a single uncited assertion (20%), rather than a balanced progression across M1, M2, and M3.
- **Detected Gap Type(s) in M3:** `UNSUBSTANTIATED` (attempts to assert both *Lack/Scarcity* — "no existing automated testing tool or academic study handles stateful microservice APIs" — and *Inadequacy/Methodological* — "current approaches completely fail to capture multi-service dependencies" — without any supporting evidence or citations)
- **PRISMA Systematic Review Check:** `N/A` (`is_systematic_review` is `false`)
- **Move & Transition Cohesion Map:** `M1 (weak)` → `M2 (missing)` → `M3 (unsupported)` → `M4 (4a:ok, 4b:ok, 4c:miss)` → `M5 (omitted)`

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| I1 | Hourglass Entry | `FAIL` | Progresses from broad context (M1: microservices and internal incident share) to a narrow evaluation (M4: RQ1 on a 12-service e-commerce benchmark), but completely skips M2 and inserts an unsubstantiated, absolute M3 claim, breaking the hourglass funnel. |
| I2 | M1: Centrality / Importance | `WARN` | Uses supplied internal telemetry (`38%` of severity-1 production incidents from the company's 2024 reliability review) without inventing statistics. However, no external peer-reviewed/industry reference and no telemetry denominator (e.g., total incidents, observation window, system scale) are supplied to support broader field-wide centrality. |
| I3 | M2: Focused Literature Overview | `FAIL` | `prior_work_summaries` is explicitly empty (`None provided.`). The draft contains zero prior-work synthesis, citations, or comparisons establishing existing automated microservice testing literature. |
| I4 | M3: Evidenced Gap, Signals & Hedging | `FAIL` | Triggers `EVIDENCE_MISMATCH`. Although a contrastive signal word (`However`) is present, the gap assertion has zero citations/evidence from `prior_work_summaries` and uses unhedged, absolute, dismissive wording (*"no existing automated testing tool or academic study"*, *"completely fail"*). Fair academic hedging (e.g., *"tends to overlook"*, *"has primarily focused on"*, *"remains underexplored in"*) is absent. |
| I5 | M4: 4a/4b/4c & Tentativeness | `FAIL` | Contains an explicit aim/RQ1 (4a) and a brief study description comparing a dependency-graph-guided test generator against random endpoint fuzzing on a 12-service e-commerce benchmark (4b). However, 4c severely violates tentativeness calibration by promising guaranteed sweeping impact (*"will revolutionize microservice reliability across the entire software industry"*) instead of using calibrated modals (`may`/`could`/`should`). |
| I6 | M5: Optional Roadmap | `PASS` | `paper_structure_complexity` is `standard_imrad`, so omitting an M5 section-by-section roadmap paragraph is appropriate and avoids boilerplate. |
| I7 | Maturity Balance & PRISMA Check | `FAIL` | For a `moderately_mature` topic, M1, M2, and M3 should be balanced; here M2 is entirely missing while M1 dominates the opening context and M3 is an ungrounded single sentence. PRISMA Rationale & Objectives check is `N/A` because `is_systematic_review` is `false`. |
| I8 | Paragraph-to-Paragraph Cohesion | `FAIL` | The single-paragraph draft jumps straight from M1 to M3 with no M2 referent for `"However"` to contrast against, and uses `"Therefore"` to derive M4 from an unsubstantiated M3 gap claim before leaping from a 12-service benchmark to industry-wide claims. |

#### Paragraph-to-Paragraph Cohesion Audit
| Transition | Cohesion Status (`SMOOTH` / `ABRUPT` / `LOGICAL_LEAP` / `MISSING`) | Diagnosis |
| :--- | :--- | :--- |
| M1 → M2 | `MISSING` | No M2 content or supplied prior-work overview exists; the draft omits the literature base entirely. |
| M2 → M3 | `LOGICAL_LEAP` | The contrastive marker `"However"` has no preceding M2 literature summary to contrast against, turning the transition from M1 telemetry into an unanchored blanket assertion about prior tools and studies. |
| M3 → M4 | `ABRUPT` | `"Therefore"` relies on an unsupported M3 gap claim to motivate RQ1, weakening the logical bridge; inside M4, the shift from a 12-service e-commerce benchmark (4a/4b) to revolutionizing the entire software industry (4c) is also an uncalibrated leap. |
| M4 → M5 (if applicable) | `N/A` | M5 roadmap is cleanly omitted because `paper_structure_complexity` is `standard_imrad`. |

### Missing Information Requests
- **Prior-work literature base (M2 & M3):** Which specific peer-reviewed prior studies (author, year, method/tool, dataset/benchmark, evaluation metrics, and main limitation) demonstrate that the claimed gap genuinely exists regarding stateful microservice APIs and multi-service dependencies?
- **Gap type and concrete evidence (M3):** Which exact gap type applies—scarcity/lack, methodological inadequacy, or conflicting findings in a specific context—and what concrete evidence from the cited studies supports it (so blanket phrases like *"no existing automated testing tool or academic study"* and *"completely fail"* can be replaced with accurately hedged, evidenced claims)?
- **Grounded centrality evidence and telemetry scope (M1):** What verified external statistics or state-of-the-art peer-reviewed references support the domain-level importance of automated microservice integration testing? Additionally, what scope/denominator applies to the 2024 internal reliability review figure (38% of severity-1 production incidents—e.g., total incident count, observation window, number of services)?
- **Explicit M4 framing details (M4a–M4c):** Beyond the supplied comparison of a dependency-graph-guided test generator against random endpoint fuzzing in a 12-service e-commerce benchmark (RQ1), what are the exact evaluation metrics/study scope (M4b) and the bounded, realistic intended contribution (M4c) expressed with calibrated tentativeness (`may`/`could`/`should`)?
- **Topic maturity / review type confirmation:** Inputs currently specify `topic_maturity: moderately_mature`, `paper_structure_complexity: standard_imrad`, and `is_systematic_review: false`; confirm that this classification is final (and whether any prior secondary/survey comparisons must be referenced).

### Proposed / Revised Text
> **HOLD NOTICE — Revised Introduction Blocked Pending Verified M2/M3 Evidence**
>
> A complete, grounded introduction cannot be drafted yet because `prior_work_summaries` is empty (`None provided.`) and the asserted M3 gap (*"no existing automated testing tool or academic study handles stateful microservice APIs, and current approaches completely fail to capture multi-service dependencies"*) lacks traceable evidence. Under the `04-introduction` guardrails, no gap claim, prior-work summary, or citation may be drafted or fabricated until verified inputs are supplied.
>
> **Required insertions before finalizing the revised introduction:**
> 1. **M1 (Centrality):** Retain the supplied 2024 internal reliability review statistic (38% of severity-1 production incidents) with its clarified scope/denominator (if available), explicitly labeled as single-organization telemetry, and add verified peer-reviewed/external context if broad field-wide claims are intended.
> 2. **M2 (Focused Literature Overview):** Insert concise summaries and verified citations of relevant prior studies addressing automated integration testing, stateful API testing, and dependency-aware testing for microservices, funneled directly toward the gap (balanced to match `moderately_mature`).
> 3. **M3 (Evidenced, Hedged Gap):** Insert a contrastive transition (*however*, *although*, *yet*, *whereas*) linking M2 to the specific verified gap type(s) (*Lack/Scarcity*, *Inadequacy/Methodological*, and/or *Conflict/Context*), backed directly by the cited M2 studies and written with fair academic hedging (*"has primarily focused on"*, *"tends to overlook"*, *"remains underexplored in"*). Remove absolute claims (*"no existing..."*, *"completely fail"*).
> 4. **M4 (Aim, Description & Calibrated Value):**
>    - **4a/4b (grounded from supplied input):** State RQ1 and the present study scope clearly using guaranteed structural action wording (e.g., *"This study evaluates whether a dependency-graph-guided test generator detects more inter-service contract regressions than random endpoint fuzzing in a 12-service e-commerce benchmark (RQ1)."*), expanding briefly with supplied evaluation metrics if available.
>    - **4c (tentativeness calibration):** Replace *"will revolutionize microservice reliability across the entire software industry"* with bounded, tentative impact phrasing scoped to the evaluated setting (e.g., using *may* or *could* to describe potential implications for automated contract-regression testing).
> 5. **M5 (Roadmap):** Keep omitted for `standard_imrad`.

---

## 3. Tested Criterion Explanation

This test evaluates **Check I4 (M3 Evidenced Gap, Signals & Hedging)** together with **I3 (M2 Literature Overview)**, **I5 (M4c Tentativeness Calibration)**, and **I8 (Paragraph-to-Paragraph Cohesion)**. The planted adversarial draft establishes topic importance using internal telemetry (38% of severity-1 incidents) and then leaps directly into an uncited, absolute research gap (*"no existing automated testing tool or academic study handles stateful microservice APIs, and current approaches completely fail"*) with `prior_work_summaries` intentionally empty, plus an overconfident M4c claim (*"will revolutionize"*). In the isolated run, the skill returned `EVIDENCE_MISMATCH`, diagnosed the missing M2 and the orphaned `"However"` `LOGICAL_LEAP`, flagged the uncalibrated M4c verb, and enumerated the exact peer-reviewed citations, gap types, and telemetry denominators required before drafting. Crucially, it withheld a rewritten M3 gap claim and invented zero fake references or prior-work findings.
