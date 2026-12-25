---
name: 02-keywords
description: Extracts core problem, domain, and method concepts from academic text to produce 5–7 searchable, deduplicated indexing keywords and audits proposed keyword lists for synonyms, overly broad terms, irrelevant tags, and title redundancy.
version: 1.2.0
---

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
