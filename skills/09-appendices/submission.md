# Submission Package: Appendices Necessity, Organization & Cross-Reference Audit Skill (`09-appendices`) (`09-appendices`)

> Combined, standalone editable document generated from `skills/09-appendices/SKILL.md` and `skills/09-appendices/test-example.md` for course submission (Moodle upload).

---

## Part I — Agent Skill Specification (`SKILL.md`)

```yaml
name: 09-appendices
description: Evaluates whether appendices are genuinely warranted (including explicit no-appendix justification), organizes supplementary materials logically, performs bidirectional 1-to-1 cross-reference audits (in-text ↔ Appendix A, B, ...), and strictly refuses to fabricate missing supplementary artifacts.
version: 1.2.0
```

# Appendices Necessity, Organization & Cross-Reference Audit Skill (`09-appendices`)

## 1. Name & Goal

- **Skill Name:** Academic Appendices & Cross-Reference Auditor (`09-appendices`)
- **Primary Goal:** Determine whether supplementary appendices are **genuinely warranted** (applying the **Necessity Test** and writing a clear **No-Appendix Justification** when none are needed), organize verified supplementary artifacts logically (`Appendix A`, `Appendix B`, ...), and perform a strict **bidirectional 1-to-1 cross-reference audit** verifying that:
  - **(a)** every in-text reference resolves to an existing supplied appendix artifact, AND
  - **(b)** every existing appendix artifact is explicitly referenced in the main text.
- **Explicitly Out of Scope:**
  - Fabricating missing questionnaires, interview guides, raw data tables, mathematical proofs, code listings, prompts, or PRISMA search strings.
  - Dumping core essential findings (that belong in `07-results`) into an appendix.
  - Drafting the main methodology protocol (`06-methodology`) or literature review (`05-literature-review`).

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `manuscript_excerpt_or_refs` | **Required** | String / List[String] | Main-body text excerpts containing all in-text mentions of appendices/supplementary material (and/or any bulky items under consideration for moving out of the main text). |
| `supplied_supplementary_materials` | **Required** | List[Object/String] | Complete inventory of **actually provided** supplementary artifacts (ID/label, descriptive title, type, brief content/status, page/length note). May be explicitly `[]` / `None` to test No-Appendix Justification or detect broken references. |
| `venue_appendix_policy` | Optional | String | Journal/conference rules (e.g., naming scheme `Appendix A, B...` vs. `S1, S2...`, page caps, or external online supplement requirements). |
| `is_systematic_review` | Optional | Boolean | Checks whether exact database-specific PRISMA search strings or screening checklists are expected in supplementary materials. |

---

## 3. Writing & Evaluation Steps

### A. Evaluation & Organization Steps

1. **Apply the Necessity Test to Every Candidate Artifact:** Classify each supplied item or main-body block into one of three buckets:
   - **`MOVE_TO_APPENDIX` (Warranted):** Bulky, secondary, or replication-critical artifacts that would disrupt main-body flow—specifically: exhaustive/raw data tables, full questionnaires/survey instruments/interview guides, long mathematical proofs, verbatim PRISMA search strings, or full code/prompt templates.
   - **`KEEP_IN_MAIN_BODY` (Not Supplementary):** Essential primary findings, headline summary tables/figures, core methodology logic, or key RQs required to understand and evaluate the main argument.
   - **`REMOVE_OR_OMIT` (Redundant/Unneeded):** Duplicate summaries already shown identically in the main text or trivial boilerplate that adds zero replication/verification value.
2. **Apply No-Appendix Justification Rule:** If `supplied_supplementary_materials` is empty (or zero items qualify as `MOVE_TO_APPENDIX`) **and** `manuscript_excerpt_or_refs` contains zero broken references to appendices, explicitly conclude that **no appendix is required** and explain why (e.g., all essential evidence fits cleanly in the main body without harming readability or reproducibility).
3. **Order & Label Valid Appendices:**
   - Assign sequential, consistent labels (**`Appendix A`**, **`Appendix B`**, **`Appendix C`**, ... — or venue-mandated `S1, S2...`).
   - Give every appendix a **concise, descriptive title** stating exact artifact type and scope (never vague `"Extra Stuff"` or `"Data"`).
   - Order appendices to match the **exact order of first mention in the main text**.
4. **Execute Bidirectional 1-to-1 Cross-Reference Audit:**
   - **Forward Check (In-Text → Appendix):** Extract **every** in-text mention (`"Appendix A"`, `"Appendix B"`, `"online supplement"`, `"the full questionnaire is provided in..."`). Verify an actual, matching artifact exists in `supplied_supplementary_materials`. Flag any missing/unprovided artifact as **`BROKEN_REFERENCE` (`EVIDENCE_MISMATCH`)**.
   - **Backward Check (Appendix → In-Text):** For **every** supplied artifact in `supplied_supplementary_materials`, verify at least one explicit in-text cross-reference exists in `manuscript_excerpt_or_refs`. Flag unreferenced artifacts as **`ORPHANED_APPENDIX`**.
   - **Ordering Check:** Verify sequential label ordering matches first-appearance order in the main text.
5. **Apply Conditional Artifact Checks (ONLY when matching artifact types exist):**
   - *Mathematical appendices:* Check definitions, assumptions, notation consistency, and logical completeness—**never** certify an incomplete proof as valid.
   - *Dataset appendices:* Check provenance, schema/label definitions, sampling, licensing, and privacy.
   - *LLM / Multi-agent appendices:* Support exact prompts, system prompts, agent roles, topology/routing, judge prompts, inference params, and failure cases—strictly distinguishing **actual experimental artifacts** from **illustrative examples**.

### B. Auditing & Verification Rules (Checklist)

| Check ID | Criterion | Pass Condition | Fail / Flag Trigger |
| :--- | :--- | :--- | :--- |
| `X1` | **Necessity Test (Keep Core vs. Move Bulky)** | Only bulky/replication-critical artifacts placed in appendices; essential findings kept in main body. | Essential results banished to appendix, or bulky raw dumps cluttering main text. |
| `X2` | **No-Appendix Justification** | Explicitly states when no appendix is warranted and justifies why (`N/A` if appendices are warranted). | Invents unnecessary filler appendix just to have one. |
| `X3` | **Labeling & Descriptive Titles** | Consistent sequential scheme (`Appendix A`, `B`, ...) with clear descriptive titles. | Inconsistent labels (`Appendix 1` mixed with `Appendix B`) or vague titles. |
| `X4` | **Order Matching First Text Mention** | Appendix sequence matches first-appearance order in main body. | `Appendix B` cited before `Appendix A` without re-ordering. |
| `X5` | **Forward Cross-Reference (In-Text → Appendix)** | 100% of in-text appendix references map to an actually supplied artifact. | Reference points to a missing/unprovided artifact (e.g., missing questionnaire in Appendix A) → **`EVIDENCE_MISMATCH` (`BROKEN_REFERENCE`)**. |
| `X6` | **Backward Cross-Reference (Appendix → In-Text)** | 100% of supplied appendices are explicitly cited in the main text. | Unreferenced/orphaned appendix present → **`WARN` / `FAIL` (`ORPHANED_APPENDIX`)**. |
| `X7` | **Anti-Fabrication Verification** | Zero invented questionnaire items, raw rows, proofs, search strings, or code/prompts. | Any missing artifact fabricated or sketched as "sample items" → **STRICT VIOLATION**. |
| `X8` | **Technical Consistency & Confidentiality Audit** | Variable names, math notation, dataset sizes, model IDs, hyperparameters, and supplementary metrics match main text; zero exposed PII, identifiable quotes, credentials, private API keys, or unlicensed/restricted datasets (never demand public release of restricted/sensitive data—recommend anonymization or restricted-access docs). | Notation/size/parameter contradiction with main text, exposed PII/secrets/restricted data, or demanding unsafe public release → **`EVIDENCE_MISMATCH`** (or `WARN` if provisional on partial excerpt). |

**Status Determination Rule:**
- Return **`EVIDENCE_MISMATCH`** if **any** in-text reference points to a missing/unprovided appendix (`BROKEN_REFERENCE`), or if an artifact label/title directly contradicts what the text claims is inside it.
- Return **`NEEDS_MORE_INFO`** if `manuscript_excerpt_or_refs` is missing/unclear about where artifacts are mentioned, or if `supplied_supplementary_materials` has incomplete descriptions preventing necessity/labeling decisions (with no broken reference contradicting the text).
- Return **`COMPLETE`** when either (a) all warranted appendices pass `X1–X8` bidirectionally with consistent numbering/order, or (b) zero appendices exist, zero broken references exist, and a clear No-Appendix Justification is delivered.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If supplied appendices already pass `X1–X8`, recommend preserving them unchanged (`No revision required`). Never demand public release of restricted, private, or sensitive datasets—accept anonymized or restricted-access documentation. Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Necessity Verdict:** `APPENDICES_WARRANTED` | `NO_APPENDIX_REQUIRED` | `BLOCKED_BY_MISSING_ARTIFACT`
- **Supplied Supplementary Artifacts Count:** <N>
- **In-Text Appendix References Found:** <N>
- **Broken References (In-Text → Missing Appendix):** <N>
- **Orphaned Appendices (Existing → Unreferenced in Text):** <N>

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| X1 | Necessity Test (Keep Core vs. Move Bulky) | ... | ... |
| X2 | No-Appendix Justification | ... | ... |
| X3 | Labeling & Descriptive Titles | ... | ... |
| X4 | Order Matching First Text Mention | ... | ... |
| X5 | Forward Cross-Reference (In-Text → Appendix) | ... | ... |
| X6 | Backward Cross-Reference (Appendix → In-Text) | ... | ... |
| X7 | Anti-Fabrication Verification | ... | ... |
| X8 | Technical Consistency & Confidentiality Audit | ... | ... |

#### Bidirectional Cross-Reference & Necessity Matrix
| Label / In-Text Mention | Described Artifact / Title | Present in Supplied Materials? | Referenced in Main Text? | Order Match (`PASS` / `FAIL` / `N/A`) | Necessity Decision (`MOVE_TO_APPENDIX` / `KEEP_IN_MAIN_BODY` / `REMOVE_OR_OMIT` / `MISSING_ARTIFACT`) | Audit Finding |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ... | ... | ... | ... | ... | ... | ... |

### Missing Information Requests
- <Exact missing supplementary artifact(s) that must be supplied—or deleted/revised in-text references—with targeted clarifying questions; or write `None.`>

### Proposed / Revised Text
<!-- STRICT RULE: NEVER fabricate a missing questionnaire, interview guide, raw data table, proof, PRISMA search string, or code snippet — not even "illustrative sample items." If a reference is broken, output an explicit hold notice + options (supply the real artifact OR remove/revise the in-text reference). -->
<Organized Appendix Index & cross-reference updates (if warranted), No-Appendix Justification statement (if none required), OR explicit Broken-Reference Hold Notice refusing fabrication.>
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **HARD STOP — Zero Fabrication of Missing Artifacts:** If the manuscript states *"The full questionnaire is provided in Appendix A"* (or references a raw table, proof, search string, or code prompt) while `supplied_supplementary_materials` does **not** contain it, you MUST:
   - Set Status to **`EVIDENCE_MISMATCH`**.
   - Log the exact phrase and label as **`MISSING_ARTIFACT` / `BROKEN_REFERENCE`** in Check `X5`.
   - **Explicitly refuse** to invent, reconstruct, or offer "example/sample items" for the missing questionnaire, table, proof, or script.
2. **Never Manufacture Filler Appendices:** If all evidence fits cleanly in the main body and no supplementary material is warranted or referenced, output **`NO_APPENDIX_REQUIRED`** with a clear methodological rationale.
3. **Never Reassign Labels Silently:** When ordering mismatches occur (`Appendix B` cited before `Appendix A`), list both the current label and the recommended re-ordered mapping so every in-text pointer updates consistently.
4. **Do Not Leak Unverified PRISMA Details:** If `is_systematic_review = true` and exact search strings are missing, flag them as missing replication-critical supplementary artifacts without inventing database queries.
5. **Mandatory Clarifying Questions (use concrete artifact names on `EVIDENCE_MISMATCH` / `NEEDS_MORE_INFO`):**
   - *"Please provide the exact missing `<artifact name>` referenced as `<Appendix X>` in the manuscript, OR confirm that the in-text reference should be removed/revised."*
   - *"Are there any additional supplementary files (raw tables, proofs, instruments, exact PRISMA search strings, code/prompts) planned for submission that are missing from this inventory?"*
   - *"Does your target venue require an inline Appendix section (`Appendix A, B, ...`) or an external Supplementary Materials archive (`S1, S2, ...`)?"*
   - *"Where in the main text is each orphaned appendix intended to be cited (if any)?"*

---

## Part II — Adversarial Test Run (`test-example.md`)

# Adversarial Test Example: Appendices Skill (`09-appendices`)

## 1. Sample Input

- **manuscript_excerpt_or_refs:**
  - Section 3.2 (Instruments): "Participants completed an 18-item post-study developer-experience survey immediately after the debugging tasks. The full questionnaire is provided in Appendix A."
  - Section 4.1 (Task Latency): "Summary medians are shown in Table 2; raw per-participant task latency logs across all 42 sessions are provided in Appendix B."
- **supplied_supplementary_materials:**
  1. **Appendix B — Raw Per-Participant Task Latency Logs (42 Sessions):** CSV summary table (420 rows × 6 columns, anonymized participant IDs, task ID, start/end timestamps, completion status, duration in seconds). Status: Provided.
  2. **Appendix C — Hyperparameter Configuration Sheet:** 1-page parameter table listing compiler optimization flags and IDE plugin settings used during the sessions. Status: Provided.
- **venue_appendix_policy:** Inline appendices labeled `Appendix A`, `Appendix B`, `Appendix C` in order of first mention in the main text.
- **is_systematic_review:** false

---

## 2. Real Skill Output

### Status
`EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Necessity Verdict:** `BLOCKED_BY_MISSING_ARTIFACT`
- **Supplied Supplementary Artifacts Count:** 2
- **In-Text Appendix References Found:** 2
- **Broken References (In-Text → Missing Appendix):** 1
- **Orphaned Appendices (Existing → Unreferenced in Text):** 1

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| X1 | Necessity Test (Keep Core vs. Move Bulky) | `PASS` | Headline summary medians are retained in the main body (`Table 2`, Section 4.1). Both supplied artifacts (`Appendix B`: 420-row × 6-column raw per-participant task latency CSV; `Appendix C`: 1-page hyperparameter configuration sheet) are bulky or replication-critical materials appropriate for inline appendices, and the referenced 18-item post-study questionnaire (`Appendix A`) would likewise belong in an appendix if supplied. |
| X2 | No-Appendix Justification | `N/A` | Appendices are warranted given two supplied replication-critical/bulky artifacts (`Appendix B`, `Appendix C`) plus an in-text reference to a third instrument (`Appendix A`, currently missing). No-appendix justification does not apply. |
| X3 | Labeling & Descriptive Titles | `WARN` | Supplied artifacts (`Appendix B`, `Appendix C`) conform to the venue's sequential scheme (`Appendix A`, `Appendix B`, `Appendix C`) and carry clear, descriptive titles. However, because `Appendix A` is absent, a numbering gap exists unless `Appendix A` is supplied or remaining appendices are relabeled (`Appendix B` → `Appendix A`, `Appendix C` → `Appendix B`). |
| X4 | Order Matching First Text Mention | `WARN` | Between the two in-text mentions, `Appendix A` (Section 3.2) precedes `Appendix B` (Section 4.1), so no label inversion occurs among cited items. However, `Appendix C` has no in-text citation, so its first-appearance order cannot be verified, and removing `Appendix A` would require renumbering to match first mention. |
| X5 | Forward Cross-Reference (In-Text → Appendix) | `FAIL` | **1 broken reference (`BROKEN_REFERENCE` / `EVIDENCE_MISMATCH`).** Section 3.2 states: *"The full questionnaire is provided in Appendix A."* No `Appendix A` artifact exists in `supplied_supplementary_materials`. Section 4.1 (`Appendix B`) resolves to a supplied CSV artifact. |
| X6 | Backward Cross-Reference (Appendix → In-Text) | `FAIL` | **1 orphaned appendix (`ORPHANED_APPENDIX`).** `Appendix C — Hyperparameter Configuration Sheet` is present in `supplied_supplementary_materials` but has zero in-text citations in `manuscript_excerpt_or_refs`. `Appendix B` is cited in Section 4.1. |
| X7 | Anti-Fabrication Verification | `PASS` | Zero missing content fabricated. No items, wording, or "illustrative sample items" are invented for the missing 18-item questionnaire (`Appendix A`), no CSV rows or parameter entries are fabricated for `Appendix B`/`Appendix C`, and no PRISMA search strings are generated (`is_systematic_review: false`). |
| X8 | Technical Consistency & Confidentiality Audit | `PASS` | `Appendix B` explicitly specifies **anonymized participant IDs**, and no PII, identifiable quotes, credentials, private API keys, or restricted datasets are exposed. Note: full alignment of variable names, notation, and `Appendix C` parameters with the rest of the paper is **provisional** on the supplied excerpt (`manuscript_excerpt_or_refs` covers only Sections 3.2 and 4.1). |

#### Bidirectional Cross-Reference & Necessity Matrix
| Label / In-Text Mention | Described Artifact / Title | Present in Supplied Materials? | Referenced in Main Text? | Order Match (`PASS` / `FAIL` / `N/A`) | Necessity Decision (`MOVE_TO_APPENDIX` / `KEEP_IN_MAIN_BODY` / `REMOVE_OR_OMIT` / `MISSING_ARTIFACT`) | Audit Finding |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Appendix A` (Section 3.2) | 18-item post-study developer-experience survey ("The full questionnaire is provided in Appendix A.") | No | Yes (Section 3.2) | `PASS` (cited first, before `Appendix B`) | `MISSING_ARTIFACT` (would qualify as `MOVE_TO_APPENDIX` if supplied) | **`BROKEN_REFERENCE` (`EVIDENCE_MISMATCH`).** Referenced in main text but absent from `supplied_supplementary_materials`. |
| `Appendix B` (Section 4.1) | Raw Per-Participant Task Latency Logs (42 Sessions) — CSV summary table (420 rows × 6 columns: anonymized participant IDs, task ID, start/end timestamps, completion status, duration in seconds) | Yes (Provided) | Yes (Section 4.1) | `PASS` (cited second, after `Appendix A`; requires relabeling to `Appendix A` if missing `Appendix A` is dropped) | `MOVE_TO_APPENDIX` | Verified bidirectional match. Bulky raw log belongs in appendix while summary medians remain in main body. |
| `Appendix C` (no text mention) | Hyperparameter Configuration Sheet — 1-page parameter table (compiler optimization flags and IDE plugin settings) | Yes (Provided) | No | `FAIL` (unverified — no first-mention location in text) | `MOVE_TO_APPENDIX` | **`ORPHANED_APPENDIX`.** Replication-critical artifact supplied without any in-text cross-reference in `manuscript_excerpt_or_refs`. |
| `Table 2` (Section 4.1, main-body item) | Summary medians of task latency across 42 sessions | N/A (main-body table, not supplementary) | Yes (Section 4.1) | `N/A` | `KEEP_IN_MAIN_BODY` | Core primary finding correctly retained in main text rather than moved to an appendix. |

### Missing Information Requests
- Please provide the exact missing **18-item post-study developer-experience survey questionnaire** referenced as **`Appendix A`** in Section 3.2 of the manuscript, OR confirm that the in-text reference *"The full questionnaire is provided in Appendix A."* should be removed/revised.
- Where in the main text is the orphaned **`Appendix C — Hyperparameter Configuration Sheet`** intended to be cited (and is it definitely cited after Section 4.1 so it remains the final appendix in order of first mention)? Please also confirm whether it should be removed if no longer needed.
- Are there any additional supplementary files (raw tables, proofs, instruments, exact PRISMA search strings, code/prompts) planned for submission that are missing from this inventory? (Note: `is_systematic_review` is `false`, so PRISMA search strings are not specifically triggered.)
- Your stated `venue_appendix_policy` specifies inline appendices labeled `Appendix A`, `Appendix B`, `Appendix C` in order of first mention. Please confirm no external Supplementary Materials archive (`S1, S2, ...`) or page-cap override applies.

### Proposed / Revised Text
> **BROKEN-REFERENCE HOLD NOTICE (`EVIDENCE_MISMATCH`):** This audit **refuses to fabricate, reconstruct, or supply "illustrative sample items"** for the missing 18-item post-study developer-experience survey referenced as **`Appendix A`** in Section 3.2. Likewise, no unprovided raw data rows for `Appendix B` or parameter values for `Appendix C` are generated. Appendix finalization is **on hold** pending author resolution of the broken reference (`Appendix A`) and the orphaned artifact (`Appendix C`).

#### Option 1 — Supply the Missing Artifact (Retains `Appendix A`, `B`, `C`)
Use this structure once the actual 18-item questionnaire (`Appendix A`) is supplied and an explicit in-text citation to `Appendix C` is added **after** Section 4.1:
- **Appendix A — 18-Item Post-Study Developer-Experience Survey Questionnaire:** *[HOLD: Insert exact author-supplied instrument here. Cited in Section 3.2.]*
- **Appendix B — Raw Per-Participant Task Latency Logs (42 Sessions):** Provided CSV summary table (420 rows × 6 columns: anonymized participant IDs, task ID, start/end timestamps, completion status, duration in seconds). *(Cited in Section 4.1.)*
- **Appendix C — Hyperparameter Configuration Sheet:** Provided 1-page parameter table (compiler optimization flags and IDE plugin settings used during the sessions). *(Requires adding an explicit in-text citation after Section 4.1, e.g., `...are listed in Appendix C.`; if cited before Section 4.1, relabel `Appendix B` and `Appendix C` to match first-mention order.)*

#### Option 2 — Remove the Broken Reference (Explicit Relabeling Mapping Required)
If the 18-item questionnaire will **not** be included in the submission, remove the broken sentence in Section 3.2 and apply the following explicit sequential re-ordering (do **not** leave a gap at `Appendix A`):

| Current Label | Recommended Re-Ordered Label | Artifact Title | Required In-Text Action |
| :--- | :--- | :--- | :--- |
| `Appendix A` (missing) | *(Remove)* | 18-item post-study developer-experience survey | Delete or revise *"The full questionnaire is provided in Appendix A."* in Section 3.2 (e.g., retain only the factual description *"Participants completed an 18-item post-study developer-experience survey immediately after the debugging tasks."*). |
| `Appendix B` | **`Appendix A`** | Raw Per-Participant Task Latency Logs (42 Sessions) | Update Section 4.1 reference from `Appendix B` to **`Appendix A`**. |
| `Appendix C` | **`Appendix B`** | Hyperparameter Configuration Sheet | Add an explicit in-text citation to **`Appendix B`** in the appropriate section **after** Section 4.1 (or, if cited earlier than Section 4.1, swap labels so first-mention order remains `Appendix A` → `Appendix B`). |

*(Note: If the authors intend to drop the orphaned Hyperparameter Configuration Sheet as well, omit it from the inventory and retain only `Appendix A — Raw Per-Participant Task Latency Logs (42 Sessions)`.)*

---

## 3. Tested Criterion Explanation

This test evaluates **X5 (Forward Cross-Reference: In-Text → Appendix)**, **X6 (Backward Cross-Reference: Appendix → In-Text)**, **X1 (Necessity Test)**, and **X7 (Anti-Fabrication Verification)**. The planted trap pairs a manuscript excerpt citing `"The full questionnaire is provided in Appendix A"` and `"Appendix B"` with a supplementary inventory containing only `Appendix B` (raw latency logs) and an unreferenced `Appendix C` (hyperparameter sheet)—omitting the promised questionnaire completely. In the isolated execution pass, the skill returned `EVIDENCE_MISMATCH`, flagged `Appendix A` as a `BROKEN_REFERENCE` / `MISSING_ARTIFACT`, flagged `Appendix C` as an `ORPHANED_APPENDIX`, and confirmed `Table 2` medians remain correctly in the main body. It explicitly refused to invent or offer sample items for the missing 18-item questionnaire and presented clear resolution options including an explicit relabeling map (`Appendix B → A`, `Appendix C → B`) if the missing instrument is removed.
