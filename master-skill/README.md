# Master Paper Orchestrator (`master-skill/`)

This directory contains the standalone **Master Writing & Auditing Orchestrator Skill** (`00-master-paper-orchestrator`, `v1.0.0`) for `ResearchMethodology2`. It coordinates all **9 standalone `v1.2.0` skills** (`01-title` through `09-appendices`) across two operating modes—**Mode A (Cohesive Paper Writing)** and **Mode B (Existing-Draft Auditing)**—without modifying any standalone skill.

---

## Core Deliverables in `master-skill/`

| File | Purpose |
| :--- | :--- |
| [SKILL.md](./SKILL.md) | Standalone Master Orchestrator Skill (`00-master-paper-orchestrator`, `v1.0.0`): dual modes, 4 separated input blocks, 9-skill writing-order pipeline, verified-findings-to-abstract walkthrough, Stage-10 cross-section consistency audit, selective re-run loop, output template, and anti-hallucination guardrails. |
| [EXECUTION_GUIDE.md](./EXECUTION_GUIDE.md) | Step-by-step operator guide for Write Mode (Mode A) and Audit Mode (Mode B), full 9-skill index table, failure-handling rules, and Moodle ZIP build instructions. |
| [sample-input.md](./sample-input.md) | Self-contained synthetic CS/AI/SE benchmark study (`PyPatchEval-240`) formatted strictly into the 4 shared input blocks with 3 concrete findings (F1 precision/F1 gain, F2 token-vs-latency trade-off, F3 null multi-line subgroup result), 2 supplied synthetic source summaries, and 1 supplied supplementary artifact (`Appendix A`). |
| [test-run-report.md](./test-run-report.md) | Focused execution trace containing: (1) Pre-Flight Input Gate check, (2) exact 9-row `Skill \| Input Passed \| Output Produced` execution table, (3) Stage-10 cross-section consistency matrix & F1–F3 abstract trace, and (4) Finding-Deletion Change-Propagation Test demonstrating selective re-runs and zero fabrication. |

---

## Quick Links to All 9 Standalone Skills (`v1.2.0`)

Links below resolve both directly on GitHub and inside the unzipped Moodle archive (`dist/master-skill-submission.zip`):

| Reading # | Writing Step | Standalone Skill | Check IDs | Primary Role |
| :-: | :-: | :--- | :--- | :--- |
| 01 | 7 | [01-title](../skills/01-title/SKILL.md) | `T1–T8` | A/B/C/D title drafting, trimming, claim-tier alignment, and PRISMA labeling |
| 02 | 8 | [02-keywords](../skills/02-keywords/SKILL.md) | `K1–K6` | 5–7 grounded indexing terms, deduplication, and title complementarity |
| 03 | 6 | [03-abstract](../skills/03-abstract/SKILL.md) | `A1–A7` | 50–150 word BPMRC abstract, tense discipline, and body reconciliation |
| 04 | 4 | [04-introduction](../skills/04-introduction/SKILL.md) | `I1–I8` | Hourglass funnel, 5-Move (M1–M5) structure, evidenced gap, and cohesion |
| 05 | 3 | [05-literature-review](../skills/05-literature-review/SKILL.md) | `L1–L6` | Topic-centric matrix, discrepancy analysis, PRISMA 2020, closed-world citations |
| 06 | 1 | [06-methodology](../skills/06-methodology/SKILL.md) | `M1–M7` | RQ ↔ Design alignment and 5-dimension reproducibility audit |
| 07 | 2 | [07-results](../skills/07-results/SKILL.md) | `R1–R6` | Pattern synthesis, 3 Informational Elements, prose↔table↔figure audit |
| 08 | 5 | [08-conclusion](../skills/08-conclusion/SKILL.md) | `C1–C7` | RQ symmetry, fresh paraphrasing, 1–3 takeaways, scope boundary, crossroads |
| 09 | 9 | [09-appendices](../skills/09-appendices/SKILL.md) | `X1–X8` | Necessity test, bidirectional 1-to-1 cross-references, confidentiality (`X8`) |

---

## Execution Pipeline at a Glance

```text
Block 1 (RQs) + Block 2 (Sources) + Block 3 (Methodology) + Block 4 (Data & Results)
        │
        ▼  Pre-Flight Input Gate (halt & ask on missing blockers — zero assumed defaults)
06-methodology → 07-results → 05-literature-review → 04-introduction → 08-conclusion → 03-abstract → 01-title → 02-keywords → 09-appendices
        │
        ▼  Stage 10 — Cross-Section Consistency Audit (6 required anchors + Body ↔ Appendices)
Selective Topological Re-Run Loop (max 2 passes; raw input conflict → EVIDENCE_MISMATCH halt)
```

---

## Build & Verify Local Moodle Archive

From the repository root (Python 3 standard library only):

```bash
# Confirm Skills 01–09 remain untouched and valid
python3 scripts/validate_repo.py

# Validate master-skill/ links, placeholders, secrets, and package dist/master-skill-submission.zip
python3 scripts/build_master_zip.py
```

On Windows with the `py` launcher:

```powershell
py scripts/validate_repo.py
py scripts/build_master_zip.py
```

Generated archives in `dist/` and `*.zip` are excluded from Git via `.gitignore`.
