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
