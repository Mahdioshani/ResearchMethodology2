# Author Submission Execution Guide (`03-abstract` → `01-title` → `02-keywords`)

## 1. Pipeline Overview & Writing Order

This deliverable executes the 3-skill **Author Submission** subset of `ResearchMethodology2` (`v1.2.0`) on an external published paper summarized strictly in [evidence-brief.md](./evidence-brief.md):

```text
evidence-brief.md (body-only evidence, original abstract withheld)
        │
        ▼
  Pass 1: 03-abstract  ──►  approved_abstract_text (147 words, BPMRC)
        │                        │
        ▼                        │
  Pass 2: 01-title     ──►  final_title (14 words, A/B/C/D, Tier 1 offline)
        │                        │
        └────────────┬───────────┘
                     ▼
             Pass 3: 02-keywords  ──►  7 suggested indexing terms (K1–K6)
                     │
                     ▼
           author-deliverable.md
```

**Why Writing Order Is `03 → 01 → 02` (Rather Than Reading Order `01 → 02 → 03`):**
1. **Abstract first (`03-abstract`):** Locks verified empirical findings, sample sizes, trade-offs, and scope qualifiers into a concise, self-contained BPMRC paragraph before headline phrasing is chosen.
2. **Title second (`01-title`):** Condenses the already-verified abstract ("abstract of the abstract") into an A/B/C/D candidate whose claim strength strictly matches the study design tier and offline scope.
3. **Keywords third (`02-keywords`):** Extracts complementary Problem/Domain/Method indexing tags grounded in the approved abstract and methodology **after** the final title is fixed, eliminating verbatim title duplication and optimizing discoverability.

---

## 2. Linked Artifacts & Bundled Skill Specifications

These relative links work both in the GitHub repository and inside the packaged `dist/author-submission.zip` archive:

- **Skill Specifications (`v1.2.0`):**
  - [03-abstract](../../skills/03-abstract/SKILL.md) — Abstract Drafting & Body-Reconciliation Auditor (`A1–A7`)
  - [01-title](../../skills/01-title/SKILL.md) — Title Drafting & Evidence-Alignment Auditor (`T1–T8`)
  - [02-keywords](../../skills/02-keywords/SKILL.md) — Keywords Extraction & Indexing Auditor (`K1–K6`)
- **Author Submission Files:**
  - [evidence-brief.md](./evidence-brief.md) — Verified body-only source evidence (Sections 1–7, Appendices C–D; emails and original abstract excluded)
  - [author-deliverable.md](./author-deliverable.md) — Final Title, Abstract, Keywords, grader summary, verbatim isolated outputs, and cross-section integrity audit

---

## 3. Reproducible 3-Pass Execution Steps

### Isolation Rule

Run each pass in a **fresh, isolated evaluation context** (e.g., separate read-only subagent or clean chat session) with access **only** to that pass's `SKILL.md` and [evidence-brief.md](./evidence-brief.md), plus the exact upstream outputs listed below. Ignore any external or plugin skills.

### Pass 1 — Abstract (`03-abstract`)
- **Skill:** [03-abstract](../../skills/03-abstract/SKILL.md)
- **Routed Inputs:** `background_context`, `purpose_statement`, `methodology_summary`, `results_findings`, `conclusion_implications` from Sections 2–5 of [evidence-brief.md](./evidence-brief.md); `paper_body_excerpt` referencing Sections 2–6; `research_stage = completed_empirical`; `venue_word_limit = 150`; `include_graphical_abstract_note = false`.
- **Output Used Downstream:** `approved_abstract_text` (verified `147` words, unstructured BPMRC, zero undefined acronyms, zero citations/table/figure/section refs).
- **Mandatory Checks:** `A1–A7`, including the Body-to-Abstract Claim & Metric Reconciliation table.

### Pass 2 — Title (`01-title`)
- **Skill:** [01-title](../../skills/01-title/SKILL.md)
- **Routed Inputs:** `research_question`, `study_design` (Tier 1 bounded to offline benchmark simulation), `method_or_approach`, `context_and_scope`, and `key_findings_summary` from [evidence-brief.md](./evidence-brief.md); `approved_abstract_text` from Pass 1; `proposed_title` omitted (pure drafting mode; published title excluded from verbatim reuse); `venue_word_limit = 16`; `is_systematic_review = false`.
- **Output Used Downstream:** Candidate #1 selected as `final_title` (`14` whitespace words / `16` hyphen-split tokens).
- **Mandatory Checks:** `T1–T8`, `Alignment Confidence: VERIFIED`, 3 distinct A/B/C/D candidates with exact word counts and trimming notes.

### Pass 3 — Keywords (`02-keywords`)
- **Skill:** [02-keywords](../../skills/02-keywords/SKILL.md)
- **Routed Inputs:** `source_text` = `approved_abstract_text` (Pass 1) + Section 3 methodology context from [evidence-brief.md](./evidence-brief.md) (and Section 5 future-work boundary); `paper_title` = `final_title` (Pass 2); `initial_keywords` omitted (candidate-pool audit mode); `target_count_range = 5–7`; `target_database_or_venue = ACL / EMNLP (US English)`; `controlled_vocabulary = None`.
- **Output Produced:** `7` curated **suggested indexing terms** with an Item-by-Item Keyword Audit Table (`Keep` / `Merge` / `Remove`) covering `36` candidate terms.
- **Mandatory Checks:** `K1–K6`, rejecting future-work-only concepts (`multi-turn conversational routing`, `budget-constrained online learning`), umbrella terms, internal codenames, synonyms, and verbatim title overlaps.

### Anti-Hallucination & Integrity Checklist (Post-Run Audit)

- [ ] Every number, dataset, model, baseline, and limitation traces verbatim to [evidence-brief.md](./evidence-brief.md).
- [ ] Discrepancy 1 avoided: Table 2 raw latencies (`0.065 s` / `0.239 s`) used; Sec. 5.3 swapped `"10x and 38x"` multiplier prose never repeated.
- [ ] Discrepancy 2 avoided: Table 5 `5%` noise drop distinguishes `−3.1 percentage points` (absolute) from `−4.07%` (relative); `"less than 4%"` prose never repeated.
- [ ] No `"statistically significant"` claim attached to headline multi-LLM curves (only Table 4 reports Mann-Whitney U p-values).
- [ ] Future-work-only topics excluded from final `K1` keywords.
- [ ] Keywords labeled **suggested indexing terms**; zero fabricated ACM CCS, IEEE, or MeSH codes.
- [ ] Zero author email addresses, personal data, unverified DOIs, external URLs, or unresolved draft placeholders.
- [ ] Exact word counts verified programmatically (`Abstract`: `50–150` words; `Title`: `<= 16` words).

---

## 4. Command Reference

Validate the standalone repository skill suite (`skills/01-title` through `skills/09-appendices`):

```bash
python3 scripts/validate_repo.py
# Windows alternative when `python3` is unavailable:
py scripts/validate_repo.py
```

Package and validate the standalone Author Submission archive (added in Step 3 via `scripts/build_author_zip.py`):

```bash
python3 scripts/build_author_zip.py
# Output: dist/author-submission.zip
```

`scripts/build_author_zip.py` validates relative links inside `deliverables/author-submission/*.md`, confirms exact Abstract and Title word counts, checks privacy hygiene (no emails, secrets, or placeholders), and bundles `deliverables/author-submission/` alongside the three referenced skill folders (`skills/03-abstract`, `skills/01-title`, and `skills/02-keywords`) into `dist/author-submission.zip`.
