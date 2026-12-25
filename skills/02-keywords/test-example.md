# Adversarial Test Example: Keywords Skill (`02-keywords`)

## 1. Sample Input

- **paper_title:** "Transformer-Based Automated Bug Triaging in Open-Source Issue Trackers"
- **source_text:** "Manual assignment of incoming software defects in large open-source repositories creates substantial triage bottlenecks and delays patch turnaround. This study evaluates fine-tuned transformer text classifiers on 18,400 GitHub issue reports spanning three multi-language projects to assign developer ownership automatically. We combine issue titles, stack traces, and historical commit metadata under stratified temporal cross-validation and compare performance against a TF-IDF linear baseline using top-1 and top-5 accuracy as well as macro-F1."
- **initial_keywords:**
  1. Bug Triaging
  2. Defect Assignment
  3. Transformer
  4. Large Language Models
  5. Computer
  6. Blockchain
  7. Issue Tracking Systems
  8. Stack Traces
  9. Temporal Cross-Validation
- **target_count_range:** 5–7
- **target_database_or_venue:** IEEE Xplore (US English)

---

## 2. Real Skill Output

### Status
`EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Target Count Range:** 5–7
- **Title Provided:** `"Transformer-Based Automated Bug Triaging in Open-Source Issue Trackers"`
- **Concept Coverage Check (from `source_text`):**
  - **Problem / Phenomenon:** assignment of incoming software defects, triage bottlenecks, delayed patch turnaround, automated developer ownership assignment
  - **Domain / Context:** large open-source repositories, GitHub issue reports, multi-language projects (and `"Issue Trackers"` in `paper_title`)
  - **Method / Technique:** fine-tuned transformer text classifiers, issue titles, stack traces, historical commit metadata, stratified temporal cross-validation, TF-IDF linear baseline, top-1 and top-5 accuracy, macro-F1

#### Item-by-Item Keyword Audit Table

| # | Candidate Term | Category (Problem / Domain / Method / Off-Topic) | Decision (`Keep` / `Merge` / `Remove`) | Triggered Rule(s) | Exact Reason & Evidence / Canonical Form |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Bug Triaging | Problem | `Merge` | `K3, K5` | Duplicate/synonym cluster with #2 (`Defect Assignment`); both describe `"assignment of incoming software defects"` / `"assign developer ownership automatically"`. Verbatim duplicate of `"Bug Triaging"` in `paper_title`. **Merge into:** `Defect Assignment`. |
| 2 | Defect Assignment | Problem | `Keep` | `K3, K5` | Grounded in `"assignment of incoming software defects"`. Concise 2-word indexing phrase; serves as canonical target for #1 while avoiding verbatim overlap with `"Bug Triaging"` in `paper_title`. |
| 3 | Transformer | Method | `Keep` | `K2, K4, K5` | Grounded in `"fine-tuned transformer text classifiers"`. Bare singular `"Transformer"` is ambiguous in IEEE Xplore (risks matching electrical engineering transformers) and overlaps verbatim with title token `"Transformer"`. **Canonical form:** `Transformer Text Classifiers`. |
| 4 | Large Language Models | Off-Topic | `Remove` | `K1` | Ungrounded over-generalization. `source_text` specifies `"fine-tuned transformer text classifiers"` and a `"TF-IDF linear baseline"`, with no mention of large language models (LLMs). |
| 5 | Computer | Domain | `Remove` | `K1, K2` | Overly broad umbrella term (explicitly disallowed non-discriminative tag that matches millions of unrelated papers) and does not appear in `source_text`. |
| 6 | Blockchain | Off-Topic | `Remove` | `K1` | Completely irrelevant and ungrounded; absent from both `source_text` and `paper_title`. |
| 7 | Issue Tracking Systems | Domain | `Keep` | `K4, K5` | Conceptually grounded in `"GitHub issue reports"` and title `"Issue Trackers"`. Standard 3-word indexing phrase; minor phrasing overlap with title `"Issue Trackers"` noted. |
| 8 | Stack Traces | Method | `Keep` | None (passes `K1–K5`) | Verbatim in `source_text` (`"stack traces"`). Concise 2-word searchable input-feature term with zero verbatim overlap with `paper_title`. |
| 9 | Temporal Cross-Validation | Method | `Keep` | None (passes `K1–K5`) | Grounded verbatim in `source_text` (`"stratified temporal cross-validation"`). Concise standard evaluation-design phrase with zero verbatim overlap with `paper_title`. |

**Summary Counts:** Initial: 9 | Kept: 5 | Merged: 1 | Removed: 3 | Newly Added (from text): 2 | Final Count: 7

**Complementarity & Normalization Notes:**
- **Venue & Spelling Normalization (IEEE Xplore, US English):** All 7 final terms use consistent US English spelling and Title Case capitalization, with no unexplained obscure acronyms. `"GitHub"` retains its proper-noun capitalization.
- **Disambiguation:** `"Transformer"` was normalized to `"Transformer Text Classifiers"` to match the exact method in `source_text` and avoid cross-domain collision with electrical transformers in IEEE Xplore.
- **Acronym / Duplicate Pruning:** `"Bug Triaging"` (#1) was merged into `"Defect Assignment"` (#2) to eliminate synonym duplication (`K3`) and reduce verbatim title duplication (`K5`).
- **Title Complementarity:** Comparing the 7 final keywords against `"Transformer-Based Automated Bug Triaging in Open-Source Issue Trackers"`: **5 terms** (`Defect Assignment`, `GitHub`, `Stack Traces`, `Commit Metadata`, `Temporal Cross-Validation`) have **zero verbatim overlap** with the title, maximizing alternate-query discoverability. Two core anchor terms carry **partial overlap** (`Transformer Text Classifiers` shares `"Transformer"` because it is the core method anchor, disambiguated by `"Text Classifiers"`; `Issue Tracking Systems` normalizes `"Issue Trackers"` to the standard 3-word indexing phrase).
- **Additions from `source_text`:** Added `GitHub` (Domain; grounded verbatim in `"GitHub issue reports"`) and `Commit Metadata` (Method; grounded verbatim in `"historical commit metadata"`) to fill the pruned slots to 7 keywords without overlap or fabrication.

### Missing Information Requests
- None.

### Proposed / Revised Text
**Final Curated Keywords (7 terms, target 5–7):**
1. `Defect Assignment` — *(Problem; grounded in: "assignment of incoming software defects" / "assign developer ownership automatically")*
2. `Issue Tracking Systems` — *(Domain; grounded in: "GitHub issue reports" and title "Issue Trackers")*
3. `GitHub` — *(Domain; grounded in: "GitHub issue reports")*
4. `Transformer Text Classifiers` — *(Method; grounded in: "fine-tuned transformer text classifiers")*
5. `Stack Traces` — *(Method; grounded in: "stack traces")*
6. `Commit Metadata` — *(Method; grounded in: "historical commit metadata")*
7. `Temporal Cross-Validation` — *(Method; grounded in: "stratified temporal cross-validation")*

**Comma-Separated (Copy-Paste Ready):**
Defect Assignment, Issue Tracking Systems, GitHub, Transformer Text Classifiers, Stack Traces, Commit Metadata, Temporal Cross-Validation

---

## 3. Tested Criterion Explanation

This test evaluates **K1 (Topical Relevance)**, **K2 (Specificity Balance)**, **K3 (Synonym/Duplicate Control)**, **K5 (Title Complementarity)**, and **K6 (Quantity Target 5–7)** via an item-by-item decision table. The planted 9-item candidate list deliberately injected a synonymous pair (`Bug Triaging` and `Defect Assignment`), an irrelevant buzzword (`Blockchain`), an overly broad umbrella word (`Computer`), and an ungrounded term (`Large Language Models`) not supported by the source text. In the isolated run, the skill returned `EVIDENCE_MISMATCH`, assigned an explicit `Keep`, `Merge`, or `Remove` decision to all 9 items with exact rule citations, and disambiguated bare `Transformer` to `Transformer Text Classifiers` for IEEE Xplore indexing. It replaced the pruned slots exclusively with verbatim grounded concepts (`GitHub`, `Commit Metadata`) to hit exactly 7 complementary terms without inventing any ungrounded terms or taxonomy IDs.
