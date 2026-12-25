---
name: 05-literature-review
description: Synthesizes strictly supplied academic sources thematically using a comparative matrix, explains discrepancies across conflicting findings via method/sample/metric analysis, applies PRISMA systematic rigor when applicable, and enforces zero-hallucination citation traceability.
version: 1.2.0
---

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
