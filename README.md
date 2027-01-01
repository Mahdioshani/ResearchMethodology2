# Academic Writing & Auditing Agent Skills (`ResearchMethodology2`)

A standalone, testable collection of **9 graduate-level Research Methodology / Scientific Paper Writing Agent Skills**. Each skill operates simultaneously as:

1. A deterministic, machine-actionable **AI Agent Skill** (`SKILL.md`) with YAML frontmatter, structured inputs, separated drafting/auditing rules, strict output format, and anti-hallucination guardrails.
2. A clearly structured, **human-gradable Markdown rubric** encoding exact graduate course criteria (including PRISMA systematic-review extensions where applicable).
3. An **adversarially verified package** (`test-example.md`) executed in an isolated evaluation pass where the evaluator received only `SKILL.md` and the sample input—never external hints.

> **Master Orchestrator Skill:** For end-to-end paper writing (Mode A) and existing-draft auditing (Mode B) across all 9 standalone skills—complete with shared 4-block input schema, Stage-10 cross-section consistency checks, selective re-run protocol, sample run, and finding-deletion trace—open **[master-skill/](master-skill/)** ([SKILL.md](master-skill/SKILL.md) · [EXECUTION_GUIDE.md](master-skill/EXECUTION_GUIDE.md)).

> **Author Submission Deliverable:** For the isolated 3-skill evaluation (`03-abstract` → `01-title` → `02-keywords`) on an external published EMNLP 2025 Findings paper, see **[deliverables/author-submission/](deliverables/author-submission/)** ([author-deliverable.md](deliverables/author-submission/author-deliverable.md) · [EXECUTION_GUIDE.md](deliverables/author-submission/EXECUTION_GUIDE.md)).

---

## Master Skill Index

| # | Skill | Core Scope & Rubric Highlights | Adversarial Edge Case Verified | Files |
| :-: | :--- | :--- | :--- | :--- |
| 01 | **Title** | "Abstract of the abstract," 4-element **A/B/C/D** construction, trimming rules, causal vs. correlational alignment, PRISMA `"Systematic Review"` label | Correlational study paired with a causal hype title (`"How ... Dramatically Reduces"`) → `EVIDENCE_MISMATCH` | [SKILL.md](skills/01-title/SKILL.md) · [test-example.md](skills/01-title/test-example.md) · [submission.md](skills/01-title/submission.md) |
| 02 | **Keywords** | Search-database indexing tags, **5–7** count target, specificity balance, synonym deduplication, spelling/acronym normalization, title complementarity | Candidate list with synonyms, irrelevant term (`Blockchain`), overly broad word (`Computer`), and ungrounded term → `EVIDENCE_MISMATCH` | [SKILL.md](skills/02-keywords/SKILL.md) · [test-example.md](skills/02-keywords/test-example.md) · [submission.md](skills/02-keywords/submission.md) |
| 03 | **Abstract** | Abstract vs. Summary, **50–150 words**, self-contained rule, **BPMRC** 5-element framework, verb tenses, body-to-abstract reconciliation | Complete B/P/M with **missing Results & Conclusion** → hard stop `NEEDS_MORE_INFO` (zero invented metrics) | [SKILL.md](skills/03-abstract/SKILL.md) · [test-example.md](skills/03-abstract/test-example.md) · [submission.md](skills/03-abstract/submission.md) |
| 04 | **Introduction** | Hourglass funnel, **5-Move Framework (M1–M5)**, gap types + hedging, tentativeness ladder (`will` → `could`), maturity balance, PRISMA Rationale/Objectives, cohesion audit | Strong M1 jumping straight to an **uncited, absolute M3 gap** with empty prior works → `EVIDENCE_MISMATCH` | [SKILL.md](skills/04-introduction/SKILL.md) · [test-example.md](skills/04-introduction/test-example.md) · [submission.md](skills/04-introduction/submission.md) |
| 05 | **Literature Review** | Topic-centric synthesis, comparative matrix, 4-axis discrepancy analysis, **PRISMA** rigor, bounded positioning, closed-world citation traceability | Two conflicting studies (`Chen2023` vs. `Alvarez2024`) → reconciled without fabricating any third-party citation (`COMPLETE`) | [SKILL.md](skills/05-literature-review/SKILL.md) · [test-example.md](skills/05-literature-review/test-example.md) · [submission.md](skills/05-literature-review/submission.md) |
| 06 | **Methodology** | **RQ ↔ Design** alignment, 5-dimension reproducibility checklist (sampling/leakage, versions, protocol/hyperparameters, stats/metrics, validity/ethics/PRISMA) | Missing sampling/splitting/leakage guards, baseline identity, and statistical test → `NEEDS_MORE_INFO` (zero assumed defaults) | [SKILL.md](skills/06-methodology/SKILL.md) · [test-example.md](skills/06-methodology/test-example.md) · [submission.md](skills/06-methodology/submission.md) |
| 07 | **Results** | RQ-linked synthesis (**Data ≠ Results**), **3 Informational Elements**, trend vocabulary, separated Generalization/Explanation/Comparison commentary, cross-consistency audit | Prose (`61.3%`) vs. `Table 1` (`54.0%`) mismatch + fused speculation → `EVIDENCE_MISMATCH` (refuses to silently pick a number) | [SKILL.md](skills/07-results/SKILL.md) · [test-example.md](skills/07-results/test-example.md) · [submission.md](skills/07-results/submission.md) |
| 08 | **Summary & Conclusion** | Intro RQ symmetry, fresh paraphrasing, **1–3 major takeaways**, **6 Core Elements** & verb tenses, null honesty, crossroads Future Work litmus test, scope boundary | `N = 35` single-course draft overgeneralizing worldwide and hiding `p = 0.42` null exam → `EVIDENCE_MISMATCH` + bounded rewrite | [SKILL.md](skills/08-conclusion/SKILL.md) · [test-example.md](skills/08-conclusion/test-example.md) · [submission.md](skills/08-conclusion/submission.md) |
| 09 | **Appendices** | Necessity Test, **No-Appendix Justification**, sequential `Appendix A, B...` titles & order, **bidirectional 1-to-1 cross-reference** audit, anti-fabrication | Missing promised questionnaire (`Appendix A`) + orphaned `Appendix C` → `EVIDENCE_MISMATCH` (zero fabricated items) | [SKILL.md](skills/09-appendices/SKILL.md) · [test-example.md](skills/09-appendices/test-example.md) · [submission.md](skills/09-appendices/submission.md) |

---

## Repository Structure

```text
.
├── README.md                         # Master index linking all 9 skills and usage instructions
├── scripts/
│   └── build_submissions.py          # Merges each skill's SKILL.md + test-example.md into submission.md
└── skills/
    ├── 01-title/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    ├── 02-keywords/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    ├── 03-abstract/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    ├── 04-introduction/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    ├── 05-literature-review/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    ├── 06-methodology/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    ├── 07-results/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    ├── 08-conclusion/
    │   ├── SKILL.md
    │   ├── test-example.md
    │   └── submission.md
    └── 09-appendices/
        ├── SKILL.md
        ├── test-example.md
        └── submission.md
```

---

## Recommended Writing-Order Pipeline & Cross-Skill Handoffs

In empirical research writing, **writing order differs from reading order**. Execute the skills from verified methods and evidence outward to framing and discovery metadata:

```text
06-methodology  →  07-results  →  05-literature-review & 04-introduction  →  08-conclusion  →  03-abstract  →  01-title & 02-keywords  →  09-appendices
```

| Source Skill Output | Downstream Skill(s) | Handoff Artifact / Verification Contract |
| :--- | :--- | :--- |
| `04-introduction` (RQs & scope) | `06-methodology`, `07-results`, `08-conclusion` | Exact RQ list drives RQ ↔ Design alignment (`M1`), RQ-mapped findings (`R1`), and symmetric closing answers (`C1`). |
| `05-literature-review` (comparative matrix) | `04-introduction` | Verified prior-work limits and citations substantiate the M2 overview and M3 research gap (`I3`, `I4`). |
| `06-methodology` (reproducible protocol) | `07-results`, `09-appendices` | Exact metric definitions, sample `N`, and baselines govern Results reconciliation; bulky configs/search strings route to Appendices. |
| `07-results` (verified findings & tables) | `03-abstract`, `08-conclusion`, `09-appendices` | Reconciled numbers populate Abstract metrics (`A7`) and 1–3 Conclusion takeaways (`C3`); raw matrices move out to Appendices (`X1`). |
| `01-title` (final trimmed title) | `02-keywords` | Final title tokens guide keyword complementarity to avoid redundant verbatim overlap (`K5`). |

---

## Mandatory Skill Schema

Every `SKILL.md` starts with YAML frontmatter (`name`, `description`, `version`) followed by five standardized sections:

1. **Name & Goal** — exact scope, drafting/auditing duties, and explicit out-of-scope boundaries.
2. **Required Inputs** — required vs. optional fields with expected types and constraints.
3. **Writing & Evaluation Steps** — separated **Drafting Steps** and deterministic **Auditing / Verification Rules** with explicit status logic.
4. **Output Format** — strict Markdown template separating:
   - `Status` (`COMPLETE` / `NEEDS_MORE_INFO` / `EVIDENCE_MISMATCH`)
   - `Audit Findings & Evidence Check`
   - `Missing Information Requests`
   - `Proposed / Revised Text` (withheld whenever required evidence is missing or conflicted)
5. **Handling Incomplete Information & Anti-Hallucination Guardrails** — explicit STOP/ASK rules prohibiting fabricated numbers, citations, causal claims, assumed methodological defaults, or missing supplementary artifacts.

---

## How to Use

### 1. As an AI Agent Skill
Provide the full contents of the relevant `skills/0X-<name>/SKILL.md` as the agent's system prompt or skill instruction, then pass your structured input fields (listed in Section 2 of that `SKILL.md`). For strict evaluation, run in a clean session with no external context or prior drafts attached.

### 2. For Course Review / Moodle Upload
Each skill folder includes a pre-built, standalone **`submission.md`** combining `SKILL.md` (with YAML frontmatter rendered cleanly in a fenced block) and `test-example.md`.

### 3. Rebuilding Submission Files
Whenever any `SKILL.md` or `test-example.md` is updated, regenerate all 9 `submission.md` files with:

```bash
python3 scripts/build_submissions.py
```

On Windows systems where the `py` launcher is configured instead of `python3`:

```powershell
py scripts/build_submissions.py
```

The script requires only the Python 3 standard library (`pathlib`, `re`, `__future__`).

### 4. Validating Repository Integrity
Run the stdlib-only validator after any edit to confirm YAML frontmatter, mandatory sections, 1-to-1 Check ID / Criterion sync (`3B ↔ Section 4 ↔ test-example.md`), valid status tokens, absence of stray placeholders/secrets, and byte-for-byte `submission.md` freshness:

```bash
python3 scripts/validate_repo.py
```

On Windows with the `py` launcher:

```powershell
py scripts/validate_repo.py
```

---

## Verification & Reproducibility Notes

- **Isolated Execution:** Every `test-example.md` output was generated in an isolated evaluator context that received strictly its own `SKILL.md` and the `Sample Input`—with zero extra instructions or cross-skill leakage.
- **`v1.2.0` Scientific Tuning:** All 9 skills enforce deterministic status precedence, 5-tier severity priority, false-positive prevention (preserving strong inputs unchanged), and conditional domain/stage modules (e.g., `ml_ai`, `llm`, `multi_agent`, `qualitative`, `theoretical`, research-stage awareness, and appendix confidentiality checks `X8`).
- **No Secrets or Personal Data:** No `.env` files, API keys, tokens, or real personal/confidential records are stored in this repository. All scenarios use synthetic CS/AI/Software Engineering research examples.
