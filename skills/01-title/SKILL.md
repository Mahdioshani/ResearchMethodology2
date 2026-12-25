---
name: 01-title
description: Drafts concise, searchable academic paper titles using the 4-element A/B/C/D construction method and audits proposed titles for strict evidence-to-claim alignment, trimming discipline, and PRISMA systematic-review labeling.
version: 1.2.0
---

# Title Drafting & Evidence-Alignment Skill (`01-title`)

## 1. Name & Goal

- **Skill Name:** Academic Title Drafting & Evidence-Alignment Auditor (`01-title`)
- **Primary Goal:** Treat the paper title as the **"abstract of the abstract"**—the first cognitive and algorithmic filter for readers, reviewers, and scholarly search indexers. Given a study's research question, study design, scope, and method, this skill:
  1. **Drafts** clear, concise, search-discoverable titles using the 4-element **A/B/C/D Construction Method** and systematic trimming rules.
  2. **Audits** any proposed title against the actual study design and evidence strength to prevent overstated causal claims, promotional hype, redundant openers, unnecessary jargon, and missing PRISMA labels.
- **Explicitly Out of Scope:**
  - Selecting or deduplicating indexing keywords (use `02-keywords`).
  - Drafting or auditing the full abstract body (use `03-abstract`).
  - Judging whether the underlying study design itself is valid or reproducible (use `06-methodology`).
  - Inventing unstated research outcomes, effect sizes, or study populations to make a title sound stronger.

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `research_question` | **Required** | String | Primary research question(s), hypothesis, or core objective of the paper. |
| `study_design` | **Required** | Enum / String | Actual empirical design (e.g., `correlational`, `observational`, `cross-sectional survey`, `exploratory case study`, `quasi-experimental`, `randomized controlled trial`, `controlled benchmark experiment`, `systematic review`). |
| `method_or_approach` | **Required** | String | Primary method, algorithm, instrument, model, or key distinguishing attribute (e.g., "regression analysis", "static analysis + developer survey", "PRISMA-guided synthesis"). |
| `context_and_scope` | **Required** | String | Population, dataset, domain, system class, or temporal/geographic boundary (e.g., "open-source Python repositories", "undergraduate CS courses"). |
| `proposed_title` | Optional | String | Existing candidate title to audit. If omitted, the skill operates in drafting mode only. |
| `key_findings_summary` | Optional | String | Brief factual summary of main findings (used strictly to verify directional claims do not exceed evidence). |
| `venue_word_limit` | Optional | Integer | Target journal/conference title length cap (word or character count). Default guideline: 10–16 words unless specified. |
| `is_systematic_review` | Optional | Boolean | Explicitly indicates whether the manuscript is a systematic literature review (`true` / `false`). Also inferred when `study_design` states systematic review. |

---

## 3. Writing & Evaluation Steps

### A. Drafting Steps (A/B/C/D Construction Method)

1. **Confirm Evidence Boundary First:** Classify `study_design` into one of three claim tiers before writing a single word:
   - **Tier 1 — Causal / Experimental** (e.g., RCT, controlled ablation with isolated manipulation, causal inference with justified identification strategy): may use directional/causal verbs (*improves*, *reduces*, *causes*, *outperforms under X*).
   - **Tier 2 — Associational / Observational / Correlational** (e.g., cross-sectional survey, mining software repositories correlation, cohort observation without manipulation): MUST use non-causal verbs/nouns (*relationship between*, *association between*, *correlation of*, *link between*, *factors associated with*, *predicts* only if predictive validation is stated).
   - **Tier 3 — Exploratory / Descriptive / Review** (e.g., case study, taxonomy, mapping study, systematic review): MUST use descriptive verbs/nouns (*characterizing*, *exploring*, *taxonomy of*, *empirical analysis of*, *systematic review of*).
2. **Extract the 4 A/B/C/D Elements:**
   - **A (Product / Object):** The primary artifact, system, variable pair, or phenomenon under study.
   - **B (Objective / Purpose):** What the research aims to accomplish (aligned strictly with the Tier from Step 1).
   - **C (Method / Key Attribute):** The distinguishing technique, analytical lens, or experimental attribute.
   - **D (Context / Scope):** The specific domain, population, dataset, or boundary condition.
3. **Assemble Draft Candidates:** Combine A, B, C, and D into 2–3 syntactically natural candidate titles placing highest-value search terms early. Valid title structures include **descriptive**, **declarative**, **question-based**, **comparative**, **benchmark/dataset**, **theoretical**, and **case study** formats—select the structure matching the actual contribution rather than forcing one pattern universally.
4. **Apply Systematic Trimming Rules:**
   - Strip redundant lead-in phrases (*"A Study of..."*, *"An Investigation into..."*, *"Research on..."*, *"Observations Regarding..."*, *"The Effect of..."* when nominalization is tighter).
   - Delete promotional or hype adjectives (*"novel"*, *"revolutionary"*, *"groundbreaking"*, *"superior"*, *"cutting-edge"*, *"best"*, *"dramatic"*).
   - Remove unexplained niche acronyms, internal lab jargon, **ambiguous noun stacks** (4+ unpunctuated stacked nouns where modifier scope becomes unclear, e.g., *"deep neural network software defect prediction optimization model"* — break with prepositions or tighten), and filler prepositions. **Exception:** do not blindly prohibit standard, widely recognized field acronyms (e.g., `LLM`, `SQL`, `EEG`, `CNN`).
   - Avoid **fluff colons/subtitles** (e.g., *"Rethinking Security: A New Dawn"*); use a colon **only** when cleanly separating `Topic: Method/Context` (e.g., *"Code Review Density and Defects: Regression Analysis"*).
   - Preserve meaningful noun modifiers so readers and search indexers immediately capture the "abstract of the abstract."
5. **Apply PRISMA Bonus Rule:** If `is_systematic_review` is `true` or `study_design` describes a systematic review, explicitly include the exact phrase **`Systematic Review`** (or **`Systematic Review and Meta-Analysis`** if a meta-analysis is explicitly stated in the input).
6. **Verify Length & Clarity:** Check each trimmed candidate against `venue_word_limit` (or the 10–16 word default guideline) and confirm every noun/verb matches the supplied inputs with zero invented claims.

### B. Auditing & Verification Rules (Checklist)

Evaluate any `proposed_title` (and every newly drafted candidate) against all eight deterministic checks:

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `T1` | **Abstract-of-the-Abstract Signal** | Clearly conveys topic, objective, and scope for first-pass readers and search indexers. | Vague, clever/cryptic, or overly narrow/generic title hiding the core contribution. |
| `T2` | **A/B/C/D Coverage** | Explicitly or implicitly represents A (Object), B (Objective), C (Method/Attribute), and D (Context/Scope). | One or more essential elements missing without justification from the input. |
| `T3` | **Redundant Openers** | Zero filler starters (e.g., "A Study of", "An Analysis of", "Towards a Preliminary Investigation of"). | Contains dead-weight opening phrases that delay core keywords. |
| `T4` | **Promotional / Hype Language** | Neutral, formal academic tone. | Contains hype words (*novel*, *breakthrough*, *revolutionary*, *game-changing*, *dramatic*, *massive*). |
| `T5` | **Jargon, Acronyms & Noun Stacks** | Terms are standard within the target discipline (widely recognized acronyms such as `LLM`, `SQL`, `EEG`, `CNN` allowed); no unexplained niche acronyms or ambiguous 4+ noun stacks. | Uses obscure internal codenames, undefined non-standard acronyms, or ambiguous 4+ unpunctuated stacked nouns. |
| `T6` | **Evidence-to-Claim Alignment** | Verb strength and contribution framing strictly match `study_design` Tier (1/2/3) and actual paper role. | Causal verbs on correlational/observational/exploratory designs; conceptual/proposal work framed as a completed experiment; benchmark/dataset misrepresented as a proposed model/algorithm; superiority claimed without adequate comparisons; or application domain confused with methodological contribution → **`EVIDENCE_MISMATCH`**. |
| `T7` | **PRISMA Systematic Review Label** | Includes `"Systematic Review"` when study is a systematic review (`N/A` otherwise). | Study is a systematic review, yet title omits `"Systematic Review"`. |
| `T8` | **Conciseness, Subtitle & Limit Compliance** | Tightly trimmed; colon/subtitle used only for clean `Topic: Method/Context`; satisfies `venue_word_limit` (or 10–16 word guideline; justify if slightly over for precision). | Wordy phrasing, duplicate concepts, fluff colon/subtitle, or violates explicit `venue_word_limit`. |

**Status Determination Rule:**
- Return **`NEEDS_MORE_INFO`** if any of the 4 required inputs (`research_question`, `study_design`, `method_or_approach`, `context_and_scope`) is missing or too ambiguous to determine the claim tier.
- Return **`EVIDENCE_MISMATCH`** if `proposed_title` exists and fails `T6` (causal overclaim) or asserts scope/results/PRISMA status contradicted by the input.
- Return **`COMPLETE`** if all required inputs are present and no `T6` mismatch exists (minor trimming improvements can still be noted as `WARN` items).

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `proposed_title` already passes cleanly, preserve it unchanged (`Preserve original title (no revision required)`). Never penalize valid discipline/design exceptions (standard field acronyms or accurate unconventional structures). Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Detected Study Design Tier:** Tier <1/2/3> — <brief justification from input>
- **Alignment Confidence:** `VERIFIED` (full evidence/findings supplied) | `PROVISIONAL` (partial info only, e.g., RQ + design without full results — do not invent missing details)
- **A/B/C/D Decomposition (from provided input):**
  - **A (Product / Object):** <value or `MISSING`>
  - **B (Objective / Purpose):** <value or `MISSING`>
  - **C (Method / Key Attribute):** <value or `MISSING`>
  - **D (Context / Scope):** <value or `MISSING`>
- **Proposed Title (if supplied):** "<exact proposed_title>" (<word count> words)

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| T1 | Abstract-of-the-Abstract Signal | ... | ... |
| T2 | A/B/C/D Coverage | ... | ... |
| T3 | Redundant Openers | ... | ... |
| T4 | Promotional / Hype Language | ... | ... |
| T5 | Jargon, Acronyms & Noun Stacks | ... | ... |
| T6 | Evidence-to-Claim Alignment | ... | ... |
| T7 | PRISMA Systematic Review Label | ... | ... |
| T8 | Conciseness, Subtitle & Limit Compliance | ... | ... |

**Evidence-Alignment Explanation:**
<Explicit explanation of why the proposed title's claim strength matches or violates the actual study design. If `EVIDENCE_MISMATCH`, name the exact offending verb/phrase and state the strongest claim tier supported by the design.>

### Missing Information Requests
- <List exact clarifying questions if Status is `NEEDS_MORE_INFO`, or write `None.`>

### Proposed / Revised Text
<!-- Omit candidate titles and write "Held pending required inputs." if Status is NEEDS_MORE_INFO. If proposed_title already passes all checks cleanly, write "Preserve original title (no revision required)." -->
1. **Recommended Title (Balanced A/B/C/D):** "<title>" (<N> words)
   - *Trimming & alignment note:* <what was removed/softened and why>
2. **Concise Alternative:** "<title>" (<N> words)
   - *Trimming & alignment note:* <what was tightened and how claim strength stays bounded>
3. **Method-Foregrounded Alternative:** "<title>" (<N> words)
   - *Trimming & alignment note:* <how C/D remain accurate to input>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **STOP on Missing Study Design:** If `study_design` is absent or vague (e.g., "we analyzed data" without specifying experimental vs. correlational/observational), **STOP** drafting causal or directional titles. Set Status to `NEEDS_MORE_INFO`.
2. **NEVER Fabricate Stronger Claims:** Never introduce verbs such as *causes*, *improves*, *accelerates*, *prevents*, *reduces*, *proves*, or *solves* unless the input explicitly establishes a causal/experimental design capable of supporting that claim.
3. **NEVER Invent Results or Scope:** Do not insert unstated performance metrics (e.g., "by 25%"), unstated populations (e.g., "in enterprise settings"), or unstated review standards (e.g., "Meta-Analysis" unless explicitly provided).
4. **Preserve Exact Evidence Gaps:** When a proposed title fails `T6` (causal claim on correlational/observational data), explain the statistical/methodological distinction (association vs. causation, confounding/directionality limits) and offer **only** non-causal alternatives grounded in the supplied input.
5. **Mandatory Clarifying Questions (use verbatim when triggering `NEEDS_MORE_INFO`):**
   - *"What is the exact study design (e.g., correlational/observational, controlled experiment, quasi-experiment, exploratory case study, or systematic review)?"*
   - *"What is the primary object or variable pair studied (A), and what exact objective is targeted (B)?"*
   - *"Which method, instrument, or analytical approach was used (C)?"*
   - *"What is the bounded context, dataset, population, or time window (D)?"*
   - *"Is this manuscript a systematic review following PRISMA guidelines (requiring 'Systematic Review' in the title)?"*
   - *"Does the target venue impose a strict title word or character limit?"*
