# Execution Guide — Master Paper Orchestrator (`master-skill/`)

This guide provides step-by-step instructions for running [SKILL.md](./SKILL.md) (`00-master-paper-orchestrator`, `v1.0.0`) in both **Write Mode (Mode A)** and **Audit Mode (Mode B)**, handling missing or conflicting evidence, and building the local Moodle ZIP archive.

---

## Standalone Skill Index (`v1.2.0`)

| Reading # | Writing Step | Skill Link | Check IDs | Key Output / Verification Role |
| :-: | :-: | :--- | :--- | :--- |
| 01 | 7 | [01-title](../skills/01-title/SKILL.md) | `T1–T8` | 4-element A/B/C/D title drafting, trimming, claim-tier alignment, PRISMA label |
| 02 | 8 | [02-keywords](../skills/02-keywords/SKILL.md) | `K1–K6` | 5–7 grounded indexing terms, deduplication, spelling normalization, title complementarity |
| 03 | 6 | [03-abstract](../skills/03-abstract/SKILL.md) | `A1–A7` | 50–150 word self-contained BPMRC abstract, tense discipline, body reconciliation |
| 04 | 4 | [04-introduction](../skills/04-introduction/SKILL.md) | `I1–I8` | Hourglass funnel, 5-Move (M1–M5) framing, evidenced M3 gap, paragraph cohesion |
| 05 | 3 | [05-literature-review](../skills/05-literature-review/SKILL.md) | `L1–L6` | Topic-centric comparative matrix, 4-axis discrepancy analysis, PRISMA 2020, closed-world citations |
| 06 | 1 | [06-methodology](../skills/06-methodology/SKILL.md) | `M1–M7` | RQ ↔ Design alignment and 5-dimension reproducibility checklist |
| 07 | 2 | [07-results](../skills/07-results/SKILL.md) | `R1–R6` | RQ-mapped findings, 3 Informational Elements, prose↔table↔figure reconciliation |
| 08 | 5 | [08-conclusion](../skills/08-conclusion/SKILL.md) | `C1–C7` | Intro RQ symmetry, fresh paraphrasing, 1–3 takeaways, scope boundary, crossroads Future Work |
| 09 | 9 | [09-appendices](../skills/09-appendices/SKILL.md) | `X1–X8` | Necessity test, No-Appendix justification, bidirectional cross-refs, confidentiality (`X8`) |

---

## Mode A — Write Mode (Cohesive Paper Writing From Scratch)

Use Mode A when assembling a new paper from a structured research package (see [sample-input.md](./sample-input.md) for a complete template).

1. **Load the Orchestrator:** Provide the full contents of [SKILL.md](./SKILL.md) as the agent's system prompt or master instruction. Ensure the agent can consult the 9 standalone `../skills/0X-<name>/SKILL.md` specifications.
2. **Prepare the 4 Strictly Separated Input Blocks:**
   - **Block 1 (`research_questions`):** Numbered RQs/objectives/hypotheses, bounded scope/context, `research_stage`, and `is_systematic_review`.
   - **Block 2 (`sources`):** Closed-world supplied prior-work summaries (`citation_key`, method, sample, metrics/findings, limits) + optional `prisma_details` (mandatory only if `is_systematic_review = true`).
   - **Block 3 (`methodology`):** `study_design`, `domain_type`, dataset/sampling/splitting & leakage guards (where applicable), variables/versions/hardware, step-by-step protocol/hyperparameters/seeds/baselines (paradigm-appropriate), analysis pipeline/metrics/tests/assumptions/corrections/`α`/uncertainty, and validity/ethics.
   - **Block 4 (`data_and_results`):** Primary tables/figure captions, RQ-mapped verified findings (including negative/null/trade-off outcomes), limitations, discovered crossroads, and `supplied_supplementary_materials` inventory (or explicitly `[]`).
   - **Optional:** `venue_constraints` (word limits, keyword range, database/venue, appendix policy, graphical abstract flag).
3. **Run the Pre-Flight Input Gate:** Verify zero blocking omissions before drafting. If a blocker is missing (e.g., missing `study_design`, missing split/leakage rule, or missing `results_findings` on a `completed_empirical` study), **STOP**, answer the block-specific clarifying questions, and re-submit. Never allow assumed defaults.
4. **Execute Steps 1–9 in Scientific Writing Order:**
   - `1. 06-methodology` → locks `rq_design_matrix` (`N`, baselines, metrics, tests, claim tier).
   - `2. 07-results` → reconciles numbers (`R5`), separates pure findings from commentary (`R3`/`R4`), preserves nulls (`R6`), and emits `verified_findings_register`.
   - `3. 05-literature-review` → indexes closed-world citations (`L6`), builds comparative matrix (`L2`), analyzes conflicts (`L3`), and emits `bounded_coverage_gaps`.
   - `4. 04-introduction` → frames M1–M4 (+ optional M5) using `bounded_coverage_gaps` and locks `locked_intro_rqs_and_objectives`.
   - `5. 08-conclusion` → grades every RQ (`C1`), distills 1–3 takeaways + null honesty (`C3`), sets `valid_evidence_boundary` (`C7`), and emits `bounded_conclusion_summary`.
   - `6. 03-abstract` → builds self-contained 50–150 word BPMRC prose pulling numbers verbatim from `verified_findings_register` (`A7`) and takeaway from `bounded_conclusion_summary`.
   - `7. 01-title` → drafts/checks A/B/C/D candidates aligned with `study_design` Tier, `approved_abstract_text`, and findings (`T6`).
   - `8. 02-keywords` → extracts 5–7 grounded, deduplicated indexing terms from `approved_abstract_text` (+ `approved_methodology_text` fallback context) complementing `final_title` (`K5`).
   - `9. 09-appendices` → applies Necessity Test (`X1`/`X2`), bidirectional cross-reference audit (`X5`/`X6`), and confidentiality/consistency audit (`X8`).
5. **Run Stage-10 Cross-Section Consistency Audit:** Verify all 6 required anchors (`S10-1` to `S10-6`) plus `S10-7` (`Body ↔ Appendices`).
6. **Handle Any Selective Re-Run (Max 2 Passes):** If any Stage-10 anchor fails due to an intra-pipeline phrasing or propagation drift, re-run only the invalidated downstream skills in topological order (table in Section 4 of [SKILL.md](./SKILL.md)), then re-run Stage 10. If the contradiction originates in raw user inputs, halt with `EVIDENCE_MISMATCH`.
7. **Collect the Standardized Output:** Confirm the `Overall Status`, `9-Skill Execution Log Table`, `Stage-10 Cross-Section Consistency Matrix`, and reading-order assembled manuscript. (See [test-run-report.md](./test-run-report.md) for a concise worked example.)

### Quick Copy-Paste Starter Prompt (Mode A)

```text
Execute Master Orchestrator Skill 00-master-paper-orchestrator in Mode A (Write Mode).
Follow master-skill/SKILL.md and all 9 standalone skills (skills/01-title through skills/09-appendices).
Run the Pre-Flight Input Gate first, execute Steps 1–9 in writing order, run Stage 10 (S10-1 to S10-7),
and obey strict zero-fabrication guardrails.

[Paste Block 1 — Research Questions]
[Paste Block 2 — Sources]
[Paste Block 3 — Methodology]
[Paste Block 4 — Data & Results]
[Optional — Venue Constraints]
```

---

## Mode B — Audit Mode (Existing-Draft Auditing)

Use Mode B when reviewing an already-written manuscript (full or partial).

1. **Load the Orchestrator & Standalone Checklists:** Provide [SKILL.md](./SKILL.md) plus the 9 standalone `SKILL.md` files.
2. **Supply Available Ground-Truth Blocks + `existing_draft`:** Paste the existing manuscript sections labeled by section name inside the optional `existing_draft` block, alongside whatever verified source summaries (Block 2), methodology specs (Block 3), and raw tables/captions/supplementary inventory (Block 4) exist.
3. **Map Sections to Standalone Skills (`01–09`):**
   - `Title` → `01-title` (`T1–T8`)
   - `Keywords` → `02-keywords` (`K1–K6`)
   - `Abstract` → `03-abstract` (`A1–A7`)
   - `Introduction` → `04-introduction` (`I1–I8`)
   - `Literature Review / Related Work` → `05-literature-review` (`L1–L6`)
   - `Methodology` → `06-methodology` (`M1–M7`)
   - `Results` → `07-results` (`R1–R6`)
   - `Summary & Conclusion` → `08-conclusion` (`C1–C7`)
   - `Appendices & In-Text Supplement Refs` → `09-appendices` (`X1–X8`)
   - *Partial-draft rule:* Clearly label any omitted section as *"absent from supplied excerpt"* rather than *"genuinely missing from the paper."*
4. **Execute Stage-10 Cross-Section Consistency Audit:** Compare the draft across all 7 anchors (`S10-1` to `S10-7`)—catching mismatches such as prose vs. table numbers, abstract vs. body metrics, causal titles on correlational designs, scope overgeneralizations in Conclusions, or broken `Appendix A` references.
5. **Review Prioritized Fixes (5-Tier Severity Ordering):**
   1. Scientific Integrity / Fabrication
   2. Evidence or Methodological Error
   3. Blocking Missing Information
   4. Clarity / Discoverability
   5. Stylistic Preference *(never elevated to `FAIL` or `EVIDENCE_MISMATCH`)*
6. **Re-Run Only Fixed Skills After Author Corrections:** Once the author resolves missing inputs or raw-data conflicts, re-run only the affected skills in topological order (never inventing replacement numbers or findings) and verify Stage 10 passes cleanly.

### Quick Copy-Paste Starter Prompt (Mode B)

```text
Execute Master Orchestrator Skill 00-master-paper-orchestrator in Mode B (Audit Mode).
Map each supplied manuscript section to skills 01–09, score exact checklist IDs (T1–X8),
run Stage 10 (S10-1 to S10-7), order findings by the 5-tier Severity Priority Tiering,
and refuse to fabricate missing evidence or silently reconcile conflicting numbers.

[Paste Block 1–4 ground-truth info available]
[Paste Optional Block — existing_draft (section-labeled)]
[Optional — Venue Constraints]
```

---

## Handling Missing Inputs, Conflicts & Finding Deletions

- **Status Precedence:** Always resolve `Overall Status` strictly as `EVIDENCE_MISMATCH` > `NEEDS_MORE_INFO` > `COMPLETE`.
- **Deleted or Unavailable Finding:** Follow the `Block 4 change` row in [SKILL.md](./SKILL.md) Section 4. Re-run `07-results` → `08-conclusion` → `03-abstract` → `01-title` (verify/tighten) → `02-keywords` (re-check) → `09-appendices` (re-check) → Stage 10. Leave `06-methodology`, `05-literature-review`, and `04-introduction` unchanged (keeping the now-unanswered RQ visible honestly rather than erasing it). See Section 4 of [test-run-report.md](./test-run-report.md) for a worked deletion trace.
- **Pass Cap:** Maximum **2** automatic selective re-run passes; raw-input contradictions halt immediately after Pass 1 with `EVIDENCE_MISMATCH`.

---

## Building & Verifying the Moodle ZIP Submission

Run from the repository root (Python 3 standard library only — no third-party packages required):

**Linux / macOS:**
```bash
# 1. Confirm standalone skills 01–09 remain untouched and valid
python3 scripts/validate_repo.py

# 2. Validate master-skill/, verify every relative link & scan for secrets/placeholders, and build the ZIP
python3 scripts/build_master_zip.py
```

**Windows (`py` launcher or direct Python 3.13):**
```powershell
py scripts/validate_repo.py
py scripts/build_master_zip.py
```

The packager creates **`dist/master-skill-submission.zip`** preserving exact relative directory paths so all links between `master-skill/*.md` and `../skills/01-title/SKILL.md` through `../skills/09-appendices/SKILL.md` continue to resolve after unzipping:

- `master-skill/README.md`
- `master-skill/SKILL.md`
- `master-skill/EXECUTION_GUIDE.md`
- `master-skill/sample-input.md`
- `master-skill/test-run-report.md`
- `skills/01-title/SKILL.md` through `skills/09-appendices/SKILL.md`

Both `dist/` and `*.zip` (plus temporary `audit_part*.md`) are listed in `.gitignore`, so the generated archive stays local and is never committed to Git.
