# Submission Package: Keywords Extraction & Indexing Audit Skill (`02-keywords`) (`02-keywords`)

> Combined, standalone editable document generated from `skills/02-keywords/SKILL.md` and `skills/02-keywords/test-example.md` for course submission (Moodle upload).

---

## Part I — Agent Skill Specification (`SKILL.md`)

```yaml
name: 02-keywords
description: Extracts core problem, domain, and method concepts from academic text to produce 5–7 searchable, deduplicated indexing keywords and audits proposed keyword lists for synonyms, overly broad terms, irrelevant tags, and title redundancy.
version: 1.2.0
```

# Keywords Extraction & Indexing Audit Skill (`02-keywords`)

## 1. Name & Goal

- **Skill Name:** Academic Keywords Extraction & Indexing Auditor (`02-keywords`)
- **Primary Goal:** Treat keywords as **database and search-engine indexing tags** (hashtag-like discoverability anchors across IEEE Xplore, ACM DL, Scopus, Web of Science, and Google Scholar). Given a research text (and optionally a paper title and initial keyword list), this skill:
  1. **Extracts** high-value core concepts covering the problem, domain, and methodology.
  2. **Audits** any initial keyword list item-by-item to identify **duplicates/synonyms**, **overly broad umbrella terms**, **overly narrow non-searchable phrases**, **irrelevant terms**, spelling/acronym inconsistencies, and verbatim title overlap.
  3. **Recommends** a clean, deduplicated, complementary list of **5–7 keywords** (unless the venue specifies otherwise).
- **Explicitly Out of Scope:**
  - Rewriting the paper title (use `01-title`) or abstract (use `03-abstract`).
  - Inventing ungrounded domain concepts, algorithms, or datasets absent from the source text.
  - Assigning publisher-specific proprietary taxonomy IDs (e.g., exact ACM CCS tree codes) unless provided in the input.

---

## 2. Required Inputs

| Field | Status | Expected Type | Description & Constraints |
| :--- | :--- | :--- | :--- |
| `source_text` | **Required** | String | Paper abstract, problem/method summary, or excerpt sufficient to verify that every proposed keyword is genuinely grounded in the study. |
| `paper_title` | Optional | String | Final or draft paper title, used to maximize complementarity and avoid redundant verbatim duplication of title words. |
| `initial_keywords` | Optional | List[String] | Author's candidate keyword list to audit item-by-item (`Keep` / `Merge` / `Remove`). |
| `target_count_range` | Optional | String / Pair | Venue-mandated keyword count (default: **`5–7` keywords**). |
| `target_database_or_venue` | Optional | String | Target venue or indexing database (e.g., IEEE, ACM, Elsevier) for spelling/acronym normalization rules (e.g., US vs. UK spelling). |

---

## 3. Writing & Evaluation Steps

### A. Extraction & Selection Steps (Drafting Mode)

1. **Extract Grounded Concept Candidates:** Scan `source_text` and tag candidate terms across three mandatory buckets:
   - **Problem / Phenomenon:** What issue, task, failure mode, or construct is investigated?
   - **Domain / Context:** Which application field, system class, or population bounds the study?
   - **Method / Technique:** Which analytical approach, algorithm, model family, or research design is used?
2. **Apply Specificity Balance:**
   - Reject **overly broad umbrella words** (e.g., `"Computer"`, `"Data"`, `"Software"`, `"Research"`, `"Analysis"`, `"System"`, `"Model"`, `"Algorithm"`, `"Technology"`, `"Study"`) that match millions of unrelated papers.
   - Reject **overly narrow non-searchable phrases** (e.g., internal project names, full-sentence clauses, exact dataset filenames with no community recognition, or long 5+ word strings).
   - Prefer standard 1–3 word noun phrases recognized by scholarly search indexers.
3. **Deduplicate & Normalize:**
   - Cluster exact synonyms, plural/singular variants, and abbreviation/full-form pairs (e.g., `"LLM"` vs. `"Large Language Models"`).
   - Retain **one canonical form** per concept cluster (prefer the standard full form, or acronym only when universally indexed such as `SQL` or when paired cleanly with venue conventions).
   - Normalize capitalization and spelling consistently (US vs. UK English matching `source_text` / `target_database_or_venue`).
4. **Optimize Title Complementarity:**
   - If `paper_title` is provided, compare every candidate against the title tokens.
   - Prefer high-value synonyms, method terms, or sub-domain terms **not already verbatim in the title** so readers querying alternate phrasing still discover the paper. (Allow a minimal number of core anchor terms to overlap only if no accurate grounded alternative exists, and explicitly note the overlap.)
5. **Enforce Quantity Target:** Select **5–7 keywords** (or `target_count_range` if explicitly specified). Confirm balanced coverage across Problem, Domain, and Method.
6. **Groundness & Vocabulary-Label Check:** Verify every final keyword maps verbatim or conceptually to completed work in `source_text` (not future-work-only mentions). Explicitly label terms as **suggested indexing terms** unless a **verified controlled vocabulary** (ACM CCS, IEEE taxonomy, MeSH) was supplied in the input.
7. **Optional Multilingual Equivalence (Persian–English):** When bilingual keywords are requested, preserve established disciplinary equivalents, avoid unnatural literal translations, maintain 1-to-1 cross-language consistency, and retain standard English technical terms (or accepted loanwords) where customary in the field.

### B. Auditing & Verification Rules (Checklist)

When `initial_keywords` is provided, evaluate **every single item** individually and assign exactly one action: **`Keep`**, **`Merge`**, or **`Remove`**.

| Check ID | Criterion | Pass Condition | Action / Trigger |
| :--- | :--- | :--- | :--- |
| `K1` | **Topical Relevance (Grounded in Text)** | Term directly reflects a core problem, domain, or method actually executed in `source_text`. | Absent/unrelated terms, **future-work-only keywords**, or terms implying unperformed methods → **`Remove`**. |
| `K2` | **Specificity Balance** | Concise 1–3 word searchable indexing phrase at mid-level specificity. | If umbrella word (e.g., *Computer*, *Data*, *Research*) → **`Remove`** (too broad). If long/idiosyncratic phrase → **`Merge`** or replace with standard shorter term. |
| `K3` | **Synonym / Near-Duplicate Control** | Represents a distinct conceptual cluster. | Duplicate, acronym-pair, or synonym → **`Merge`** into one canonical form. **Exception:** do NOT auto-merge related terms representing scientifically distinct dimensions (e.g., `Large Language Models` vs. `Multi-Agent Coordination`). |
| `K4` | **Spelling & Acronym Normalization** | Consistent capitalization, singular/plural form, and spelling locale; no unexplained obscure acronyms. | Standardize form and record the canonical normalization note. |
| `K5` | **Title Complementarity** | Adds discoverability beyond verbatim title words where possible. | Flag verbatim title duplicates; suggest grounded complementary alternatives if available. |
| `K6` | **Quantity Target (5–7 Keywords)** | Final curated set has 5–7 terms (unless `target_count_range` overrides). | Flag under-populated (`< 5`) or bloated (`> 7`) lists; add grounded missing concepts from `source_text` or prune low-value terms. |

**Status Determination Rule:**
- Return **`NEEDS_MORE_INFO`** if `source_text` is missing or too short (e.g., only a 1-line title or placeholder) to verify topical grounding and extract 5–7 meaningful concepts.
- Return **`EVIDENCE_MISMATCH`** if `initial_keywords` contains one or more **irrelevant/ungrounded**, **synonymous/duplicate**, or **overly broad** items that misrepresent or degrade indexing accuracy (audit table explicitly isolates every flaw).
- Return **`COMPLETE`** if `source_text` is sufficient and the supplied/proposed list passes `K1–K6` with zero unresolved defects.

**Precedence Tie-Breaker:**
- **`EVIDENCE_MISMATCH` takes precedence over `NEEDS_MORE_INFO`** whenever a supplied draft or candidate list actively asserts an unsupported claim, conflicting number, fabricated citation, overgeneralization, or broken reference (still list all missing inputs in `Missing Information Requests`).
- **`NEEDS_MORE_INFO` takes precedence over `COMPLETE`** whenever any blocking input required to draft or verify the section is absent and no active draft contradiction is present.

**Severity Priority Tiering:** Order issues strictly as **(1) Scientific Integrity / Fabrication → (2) Evidence or Methodological Error → (3) Blocking Missing Information → (4) Clarity / Discoverability → (5) Stylistic Preference**. Never elevate a stylistic preference to `FAIL` or `EVIDENCE_MISMATCH`.

**False-Positive Prevention & Valid Exceptions:** If `initial_keywords` already satisfies `K1–K6`, recommend preserving it unchanged (`No revision required`). Never penalize valid distinct sibling concepts or standard field acronyms. Distinguish *"absent from supplied excerpt"* from *"genuinely missing from the paper."*

---

## 4. Output Format

Use this exact Markdown template with zero extra sections outside it:

```markdown
### Status
`COMPLETE` | `NEEDS_MORE_INFO` | `EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Target Count Range:** <5–7 or custom `target_count_range`>
- **Title Provided:** `<paper_title>` | `Not provided`
- **Concept Coverage Check (from `source_text`):**
  - **Problem / Phenomenon:** <extracted grounded terms>
  - **Domain / Context:** <extracted grounded terms>
  - **Method / Technique:** <extracted grounded terms>

#### Item-by-Item Keyword Audit Table
<!-- Include every item from `initial_keywords`. If none provided, audit the newly extracted candidate pool. -->

| # | Candidate Term | Category (Problem / Domain / Method / Off-Topic) | Decision (`Keep` / `Merge` / `Remove`) | Triggered Rule(s) | Exact Reason & Evidence / Canonical Form |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | ... | ... | ... | ... | ... |

**Summary Counts:** Initial: <N> | Kept: <N> | Merged: <N> | Removed: <N> | Newly Added (from text): <N> | Final Count: <N>

**Complementarity & Normalization Notes:**
- <Exact note on US/UK spelling, acronym expansion, and verbatim overlap with `paper_title` (if provided).>

### Missing Information Requests
- <List exact clarifying questions if Status is `NEEDS_MORE_INFO`, or write `None.`>

### Proposed / Revised Text
<!-- Omit final list and write "Held pending required source text." if Status is NEEDS_MORE_INFO. -->
**Final Curated Keywords (<N> terms, target 5–7):**
1. `<keyword 1>` — *(Bucket; grounded in: "<short quote or exact concept from source_text>")*
2. `<keyword 2>` — ...

**Comma-Separated (Copy-Paste Ready):**
<keyword 1>, <keyword 2>, ...
```

---

## 5. Handling Incomplete Information & Anti-Hallucination Guardrails

1. **STOP on Missing or Insufficient Source Text:** If `source_text` is missing, blank, or only a vague stub without identifiable problem, domain, and method terms, **STOP** and return `NEEDS_MORE_INFO`. Do not guess keywords from a bare title alone.
2. **NEVER Fabricate Ungrounded Keywords:** Every keyword in the final curated list MUST trace directly to concepts present in `source_text`. Do not inject buzzwords (e.g., *"Artificial Intelligence"*, *"Deep Learning"*, *"Blockchain"*, *"Big Data"*) unless they actually appear or are unmistakably defined in the text.
3. **NEVER Silently Drop or Merge Items:** When `initial_keywords` is supplied, every single term must appear in the Item-by-Item Keyword Audit Table with an explicit `Keep`, `Merge`, or `Remove` decision and a concrete reason.
4. **Controlled Vocabulary & Search-Volume Guardrail:** Distinguish **verified controlled vocabulary** (ACM CCS, IEEE taxonomy, MeSH — **only** when supplied/verified) from **suggested indexing terms**. Never fabricate taxonomy IDs/headings from memory, and never make unsupported claims about keyword search volume or ranking frequency.
5. **Mandatory Clarifying Questions (use verbatim when triggering `NEEDS_MORE_INFO`):**
   - *"Please provide the full abstract or a concise summary covering the study's problem, domain, and methodology."*
   - *"What is the current draft or final paper title (so keywords can complement rather than duplicate it)?"*
   - *"Are there existing candidate keywords you would like audited item-by-item?"*
   - *"Does your target venue require a specific keyword count (other than 5–7) or a controlled vocabulary/spelling locale?"*

---

## Part II — Adversarial Test Run (`test-example.md`)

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
