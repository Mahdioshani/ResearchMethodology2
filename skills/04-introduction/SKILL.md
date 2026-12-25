---
name: 04-introduction
description: Structures academic paper introductions using the hourglass funnel and 5-Move Framework (M1–M5), checks M1–M3 maturity balance and PRISMA rationale/objectives, audits paragraph-to-paragraph cohesion, and rejects unsupported M3 research gaps.
version: 1.2.0
---

# Introduction Structure, Gap-Evidence & Cohesion Skill (`04-introduction`)

## 1. Name & Goal

- **Skill Name:** Academic Introduction 5-Move & Gap-Verification Auditor (`04-introduction`)
- **Primary Goal:** Guide an introduction logically through an **hourglass entry** (broad context → focused problem → evidenced gap → explicit aim/RQ) using the **5-Move Framework (M1–M5)**, and audit paragraph-to-paragraph logical cohesion, contrastive hedging, tentativeness calibration, topic-maturity balance, and PRISMA rationale/objectives (when applicable).
- **Explicitly Out of Scope:**
  - Conducting an exhaustive comparative literature synthesis (use `05-literature-review`).
  - Inventing citations, statistics, or prior-work limitations to prop up an unsupported research gap.
  - Designing empirical sampling or analysis protocols (use `06-methodology`).
  - Summarizing final results or writing the conclusion (use `07-results` and `08-conclusion`).

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `topic_and_importance` | **Required** | String | Domain significance, real-world/scientific stakes, and any verified background facts or statistics (M1). |
| `prior_work_summaries` | **Required** | List[Object/String] | Explicitly supplied citations/summaries of prior studies establishing the focused literature base (M2) and concrete evidence for the gap (M3). |
| `research_gap_claim` | **Required** | String | Claimed limitation, contradiction, omission, or unresolved issue in existing literature (M3). |
| `research_purpose_and_rq` | **Required** | String | Explicit research aim, objective, or research question(s) (M4a), present-study description (M4b), and intended value/contribution (M4c). |
| `draft_introduction` | Optional | String | Existing introduction draft to audit move-by-move and paragraph-by-paragraph. |
| `topic_maturity` | Optional | Enum | `emerging`, `moderately_mature`, or `mature` (used to calibrate M1 length vs. M2/M3 depth). |
| `paper_structure_complexity` | Optional | Enum | `standard_imrad`, `complex_multi_phase`, `theoretical`, or `unusual` (determines whether M5 roadmap is recommended). |
| `is_systematic_review` | Optional | Boolean | When `true`, enforces explicit PRISMA **Rationale** and **Objectives** elements inside the introduction. |

---

## 3. Writing & Evaluation Steps

### A. Drafting Steps (Hourglass & 5-Move Framework)

1. **Apply Hourglass Funnel Entry:** Sequence text from broad domain importance (M1) → targeted subset of relevant prior studies (M2) → narrowed, evidenced gap (M3) → focused aim/research question(s) (M4) → optional structural roadmap (M5). Both **linear (`M2 → M3`)** and **interleaved (`M2a → M3a → M2b → M3b`)** literature-and-gap progressions are valid; never penalize a well-structured interleaved introduction as out of order.
2. **Calibrate Balance to Topic Maturity:**
   - *Emerging topic:* Longer M1 (establish relevance, key features, definitions) and concise M2/M3.
   - *Mature topic:* Brief M1 (do not over-explain basics to experts) and richer, sharply differentiated M2/M3.
   - *Moderately mature topic:* Balanced allocation across M1, M2, and M3.
3. **Draft the 5 Moves (M1–M5):**
   - **M1 — Establishing Centrality / Importance:** Anchor importance using **only** supplied statistics, state-of-the-art context, or key technical features. **Rule:** *Practical or societal importance ≠ scientific research gap*—showing a domain matters commercially or socially does not establish a scientific gap.
   - **M2 — Focused Literature Overview:** Synthesize only relevant supplied prior works (`prior_work_summaries`), funneling directly toward the gap (avoid encyclopedic tangents). Check for **indirect / double referencing** (citing Paper A solely via Paper B without consulting Paper A) and flag it whenever detected in a draft—recommend consulting and citing the primary source directly or explicitly labeling the secondary citation.
   - **M3 — Indicating the Research Gap (Evidence Required):**
     - Classify the gap into one or more of the **3 Gap Types**:
       1. *Lack / Scarcity Gap* (little or no prior work addresses X).
       2. *Inadequacy / Methodological Limitation Gap* (prior work has assumptions, weak metrics, or flaws).
       3. *Conflict / Unresolved Context Gap* (prior findings conflict or have not been tested in context Y).
     - Use contrastive signal words (*however*, *although*, *nevertheless*, *yet*, *despite*, *whereas*) **and/or negative gap flashers** (*few studies*, *little attention*, *rarely*, *limited*, *fails to account for*, *unexplored*).
     - Apply **fair academic hedging** when critiquing prior work (*"tends to overlook"*, *"has primarily focused on"*, *"remains underexplored in"*, *"appears limited when"* — never dismissive insults).
     - **Gate Rule:** Every M3 gap statement MUST cite concrete evidence from `prior_work_summaries`. Screen for **false gaps** (narrow search/author unfamiliarity, claims too broad to verify, or gaps disconnected from the proposed contribution) and **strawman representations** of prior work. If no citations/evidence support the gap, **flag M3 as unsupported** and do not draft an asserted gap.
   - **M4 — Stating Research Purpose & Value:**
     - **4a Explicit Aim & RQ Quality:** State exact objective / RQ(s). Flag RQs that are **double-barreled** (packing unrelated questions), **unanswerable** by the stated method, **presupposing** the desired outcome, or merely **objectives/hypotheses mislabeled as RQs**.
     - **4b Present Research Description:** Summarize what the study actually does (method/scope).
     - **4c Value / Contribution:** Distinguish genuine scientific/methodological/empirical/dataset contributions from routine engineering or implementation features presented as scientific novelty. Frame expected significance using calibrated **Degrees of Tentativeness** (`will` [guaranteed structural action, e.g., *"this study will examine"*] → `would` → `should` → `may` → `could` [tentative broader impact/implication]).
   - **M5 — Optional Paper Organization / Roadmap:** Include a brief section-by-section roadmap **only** when `paper_structure_complexity` is complex, theoretical, or non-standard (`standard_imrad` may omit M5 cleanly).
4. **Apply PRISMA Review Rule (when `is_systematic_review = true`):** Explicitly include a labeled **Rationale** (why this systematic review is needed now relative to existing reviews) and explicit **Objectives** (framed around Population/Problem, Intervention/Method, Comparison, Outcome/Context or equivalent research question elements).
5. **Audit Paragraph-to-Paragraph Cohesion:** Verify explicit thematic bridges / given-to-new progression across every transition (`M1 → M2`, `M2 → M3`, `M3 → M4`, and `M4 → M5` if present).

### B. Auditing & Verification Rules (Checklist)

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `I1` | **Hourglass Entry** | Smooth progression from broad context to focused problem/RQ using either **linear (`M2 → M3`)** or valid **interleaved (`M2a → M3a → M2b → M3b`)** structure. | Abrupt jump, unfocused digression, or RQ buried before context. |
| `I2` | **M1: Centrality / Importance** | Importance supported by grounded stats, SOTA context, or key features without conflating domain importance with a scientific gap. | Vague hype ("nowadays everything uses AI"), unverified statistics, or treating practical/societal importance alone as a scientific gap. |
| `I3` | **M2: Focused Literature Overview** | Synthesizes supplied prior works (linear or interleaved with M3) leading purposefully to the gap; avoids indirect/double referencing. | Missing prior work, off-topic survey dump, author-centric laundry list, or unflagged indirect/double referencing (citing Paper A solely via Paper B). |
| `I4` | **M3: Evidenced Gap, Signals & Hedging** | States 1+ of the 3 gap types backed by **explicit citations/evidence**, uses contrastive signals (*however*, *although*, *yet*) and/or **negative gap flashers** (*few studies*, *little attention*, *rarely*, *limited*, *fails to account for*, *unexplored*), and critiques fairly with hedging. | Unsubstantiated/uncited gap, practical importance misframed as gap, **false gap** (narrow search, unverifiable breadth, disconnected from contribution), **strawman critique**, missing signal, or harsh unhedged wording → **`EVIDENCE_MISMATCH`** (or `NEEDS_MORE_INFO` if inputs omitted). |
| `I5` | **M4: 4a/4b/4c & Tentativeness** | Clear non-double-barreled, answerable, non-leading RQ/aim (4a); study description (4b); genuine scientific contribution separated from routine engineering (4c); calibrated modal verbs (`will`→`would`→`should`→`may`→`could`). | Missing aim/RQ, double-barreled/unanswerable/leading/mislabeled RQ, routine engineering claimed as scientific novelty, or overconfident certainty (*"will revolutionize"* / *"proves"*). |
| `I6` | **M5: Optional Roadmap** | Included when complex/theoretical/unusual; cleanly omitted or brief when standard IMRaD. | Cluttered boilerplate roadmap in a trivial paper, or missing roadmap in a complex/unusual structure. |
| `I7` | **Maturity Balance & PRISMA Check** | M1 vs. M2/M3 ratio fits `topic_maturity`; PRISMA Rationale & Objectives present if systematic review (`N/A` otherwise). | Overlong textbook M1 on a mature topic, or systematic review missing Rationale/Objectives. |
| `I8` | **Paragraph-to-Paragraph Cohesion** | Logical transitions link `M1 → M2 → M3 → M4` (or valid interleaved `M2a → M3a → M2b → M3b → M4`) with no orphaned jumps. | Disconnected paragraphs, missing topic bridges, or logical leap from M1 straight to M4. |

**Status Determination Rule:**
- Return **`EVIDENCE_MISMATCH`** if `draft_introduction` or `research_gap_claim` asserts an unsubstantiated/unsupported M3 gap (lacking citations/concrete evidence of what prior works lack) or states fabricated statistics/prior-work claims.
- Return **`NEEDS_MORE_INFO`** if required input fields (`topic_and_importance`, `prior_work_summaries`, `research_gap_claim`, or `research_purpose_and_rq`) are missing or empty so a valid grounded introduction cannot be drafted.
- Return **`COMPLETE`** only when M1–M4 are grounded with traceable evidence, gap justification is substantiated, cohesion is verified, and no unsupported claims remain.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `draft_introduction` already satisfies `I1–I8`, recommend preserving it unchanged (`No revision required`). Treat M1–M5 as a logical progression—not a rigid one-move-per-paragraph template—and respect theoretical and qualitative introduction norms. Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Topic Maturity Balance Assessment:** <`emerging` / `moderately_mature` / `mature` / `unspecified`> — <ratio critique of M1 vs. M2/M3>
- **Detected Gap Type(s) in M3:** <Lack/Scarcity | Inadequacy/Methodological | Conflict/Context | `UNSUBSTANTIATED`>
- **PRISMA Systematic Review Check:** <`PASS` / `FAIL` / `N/A`>
- **Move & Transition Cohesion Map:** `M1 (<present/weak/missing>)` → `M2 (<present/weak/missing>)` → `M3 (<evidenced/unsupported/missing>)` → `M4 (4a:<ok/miss>, 4b:<ok/miss>, 4c:<ok/miss>)` → `M5 (<included/omitted/recommended>)`

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| I1 | Hourglass Entry | ... | ... |
| I2 | M1: Centrality / Importance | ... | ... |
| I3 | M2: Focused Literature Overview | ... | ... |
| I4 | M3: Evidenced Gap, Signals & Hedging | ... | ... |
| I5 | M4: 4a/4b/4c & Tentativeness | ... | ... |
| I6 | M5: Optional Roadmap | ... | ... |
| I7 | Maturity Balance & PRISMA Check | ... | ... |
| I8 | Paragraph-to-Paragraph Cohesion | ... | ... |

#### Paragraph-to-Paragraph Cohesion Audit
| Transition | Cohesion Status (`SMOOTH` / `ABRUPT` / `LOGICAL_LEAP` / `MISSING`) | Diagnosis |
| :--- | :--- | :--- |
| M1 → M2 | ... | ... |
| M2 → M3 | ... | ... |
| M3 → M4 | ... | ... |
| M4 → M5 (if applicable) | ... | ... |

### Missing Information Requests
- <Exact evidence, citations, prior-work limitations, statistics, or RQ details required to justify M1–M4; or write `None.`>

### Proposed / Revised Text
<!-- STRICT RULE: If M3 gap evidence or citations are missing, DO NOT draft an asserted gap claim or invent citations. You may provide only a held notice specifying what verified evidence must be inserted before finalizing M3. -->
<Cohesive, move-labeled revised introduction OR exact hold notice listing required citations/evidence.>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **HARD STOP on Unsupported M3 Gaps:** Never accept or write blanket, uncited gap claims such as *"No study has ever examined..."*, *"Existing methods completely fail..."*, or *"Prior research ignores X."* If `prior_work_summaries` does not contain concrete, traceable evidence demonstrating what prior studies actually tested and omitted, set Status to **`EVIDENCE_MISMATCH`** (if asserted in a draft/claim) or **`NEEDS_MORE_INFO`** (if omitted), and specify the exact citations/comparisons needed.
2. **NEVER Fabricate Citations or Statistics:** Never invent author names, publication years, DOIs, percentages, market sizes, defect rates, or prior-work findings to flesh out M1, M2, or M3. Flag **indirect / double referencing** (citing Paper A solely via Paper B) in M2/M3 rather than silently endorsing it as direct primary evidence.
3. **Never Overstate M4c Impact:** Calibrate impact verbs strictly down the tentativeness ladder (`will` for study actions; `may`/`could` for broader downstream outcomes). Do not promise industry-wide transformation.
4. **Never Force M5 Boilerplate:** Do not add a filler section-roadmap paragraph unless paper complexity genuinely warrants it.
5. **Mandatory Clarifying Questions (tailor to the specific topic when M3 or inputs are unsupported):**
   - *"Which specific peer-reviewed prior studies (author, year, method, dataset/sample, and main limitation) demonstrate that the claimed gap genuinely exists?"*
   - *"Which exact gap type applies—scarcity/lack, methodological inadequacy, or conflicting findings in a specific context—and what concrete evidence supports it?"*
   - *"What verified statistics or state-of-the-art references support the importance claim in M1?"*
   - *"What are the explicit research question(s) (M4a), exact study approach (M4b), and bounded intended contribution (M4c)?"*
   - *"Is this topic emerging, moderately mature, or mature, and is the paper a systematic review requiring PRISMA Rationale and Objectives?"*
