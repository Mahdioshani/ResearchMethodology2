# Master Orchestrator Test-Run Report (`PyPatchEval-240`)

> **Scope Note:** Focused, gradable execution trace of [SKILL.md](./SKILL.md) (`00-master-paper-orchestrator`, `v1.0.0`) run on [sample-input.md](./sample-input.md) (`PyPatchEval-240` synthetic CS/AI/SE benchmark fixture). Zero external papers, DOIs, or unprovided datasets are cited or fabricated. Full prose manuscript assembly is reserved for the downstream workshop; this report captures the exact gate verdicts, 9-skill execution log, Stage-10 consistency audit, and Finding-Deletion propagation trace.

---

## 1. Run Summary & Pre-Flight Input Gate

- **Mode:** Mode A — Cohesive Paper Writing (baseline) + Selective Re-Run Test (Section 4)
- **Baseline Overall Status:** `COMPLETE` *(precedence check: 0 `EVIDENCE_MISMATCH`, 0 `NEEDS_MORE_INFO`)*
- **Venue Defaults Applied:** Title `≤ 16` words; Abstract `50–150` words (unstructured); Keywords `5–7` terms (US English, *suggested indexing terms*); inline `Appendix A`.

| Input Block | Gate Status | Verified Contents / Blocker Check |
| :--- | :---: | :--- |
| **Block 1 — Research Questions** | `PASS` | `3` explicit RQs (`RQ1–RQ3`), `H1–H3`, scope (`N = 240` single-file synthetic Python `3.11`), `research_stage = completed_empirical`, `is_systematic_review = false`. |
| **Block 2 — Sources** | `PASS` | `2` closed-world synthetic summaries (`SynthSourceA_2023`, `SynthSourceB_2024`) with methods, samples, metrics, and limits; PRISMA `N/A`. |
| **Block 3 — Methodology** | `PASS` | `study_design = controlled benchmark experiment` (Tier 1 bounded), `domain_type = llm`, fixed `N = 240` zero-shot benchmark (`120` scenarios), AST-hash dedup (`0` dupes), exact model/library/OS/hardware versions, frozen prompt + static flags, `seed = 42`, `3` repeats, Holm-Bonferroni (`m = 3`, `α = 0.05`), validity & ethics complete. |
| **Block 4 — Data & Results** | `PASS` | `Table 1`, `Table 2`, `Figure 1` caption (no plot image), `3` findings (`F1`, `F2`, `F3`), `primary_source_note`, `4` limitations, `2` crossroads, and supplied `Appendix A` (zero PII/secrets). |
| **Optional — Venue Constraints** | `PASS` | Word limits, keyword count, US spelling, inline appendix policy supplied; `existing_draft` omitted (`N/A` in Mode A). |

---

## 2. 9-Skill Execution Trace Table (Baseline Run — Writing Order)

| Step | Skill Name | Input Passed | Output Produced |
| :-: | :--- | :--- | :--- |
| 1 | `06-methodology` | Block 1 (`RQ1–RQ3`, `is_systematic_review=false`) + Block 3 (`controlled benchmark experiment`, `llm`, `PyPatchEval-240`, `synth-coder-7b-instruct-v2.1`, `mypy 1.11.2`, `ruff 0.6.4`, Holm `m=3`) | **`COMPLETE` (`M1–M7` pass).** Emits `rq_design_matrix`: locked `N = 240` (`144` short, `96` multi-line), Tier 1 causal attribution bounded to fixture, `Appendix A` routed for prompt/flags; `llm` checks verified (prompt, `temp=0.0`, grammar parser, `0` invalid outputs, single-call budget parity). Note: no separate Precision/F1 bootstrap CI logged as residual limit. |
| 2 | `07-results` | `rq_design_matrix` (Step 1) + Block 1 (`RQ1–RQ3`) + Block 4 (`Table 1`, `Table 2`, `Figure 1` caption, `F1–F3`, `primary_source_note`) | **`COMPLETE` (`R1–R6` pass).** `Table 1↔Table 2↔Figure 1` reconciled 100% (unrounded integer counts). Emits `verified_findings_register`: **F1** (`P 74.42%→83.04%`, `+8.62 pp`; `F1 77.11%→80.17%`, `+3.06 pp` desc.; `Acc 76.25%→80.83%`, McNemar `b=3,c=14,p=0.0127,p_adj=0.0127`; `R 80.00%→77.50%`, `-2.50 pp`), **F2** (`66/240` short-circuited; tokens `620.0→449.5`, `-27.5%`, sign test `p_adj<0.0001`, `|r|=1.00`; median latency `1.42 s→1.73 s`, `+0.31 s`, `+21.83%`, Wilcoxon `p_adj=0.0008`, `r=0.26`), **F3** (multi-line `n=96`: `Acc 71.88%→71.88%`, McNemar `b=2,c=2,p=1.0000` unadj., `F1 72.16%→70.97%` [`-1.20 pp` desc.]; short `n=144`: `Acc 79.17%→86.81%`, McNemar `b=1,c=12,p=0.0034` unadj., `F1 80.26%→86.33%` desc.). Pure findings separated from hedged commentary; plot image noted as unsupplied. |
| 3 | `05-literature-review` | Block 1 (`RQ1–RQ3`, scope, `is_systematic_review=false`) + Block 2 (`SynthSourceA_2023`, `SynthSourceB_2024`, `thematic`) | **`COMPLETE` (`L1–L6` pass; `L4=N/A`).** Whitelist `2/2` matched (0 external citations). Comparative matrix marks Java precision/recall (`0.71`/`0.64`) and Python F1/tokens (`0.79`/`640`) **incomparable** across language, method, and metric axes. Emits `bounded_coverage_gaps`: no supplied study pairs static pre-filtering with LLM validation on Python patches or reports latency and patch-length subgroups. |
| 4 | `04-introduction` | Block 1 (`RQ1–RQ3`, `moderately_mature`, `standard_imrad`) + Block 2 (`topic_and_importance`) + `bounded_coverage_gaps` (Step 3) + method scope (Step 1) | **`COMPLETE` (`I1–I8` pass; `I6` M5 omitted cleanly; `I7`: `moderately_mature` balance `PASS`, PRISMA `N/A`).** Hourglass `M1→M2→M3→M4` cohesion `SMOOTH`; M3 inadequacy/context gap cited strictly to `SynthSourceA_2023` and `SynthSourceB_2024` with hedging. Locks `locked_intro_rqs_and_objectives` (`RQ1–RQ3`, non-double-barreled, answerable; calibrated modals `will`/`may`). |
| 5 | `08-conclusion` | `locked_intro_rqs_and_objectives` (Step 4) + `verified_findings_register` (Step 2) + Block 1 scope + Block 3 design + Block 4 (`study_limitations`, `discovered_crossroads`) | **`COMPLETE` (`C1–C7` pass).** Grades `RQ1=Answered`, `RQ2=Answered`, `RQ3=Answered (exploratory)`. Emits `bounded_conclusion_summary`: **3 big jewels** (precision/F1 gain with `-2.50 pp` recall dip; `-27.5%` token vs. `+0.31 s` latency trade-off; null multi-line accuracy result); scope locked to `N=240` single-file synthetic Python `3.11` patches; Future Work grounded in `2` discovered crossroads (daemon `mypy` / AST fast-path; static warnings as hints rather than hard rejects). |
| 6 | `03-abstract` | Intro B/P (Step 4) + Method M (Step 1) + `verified_findings_register` R (Step 2) + `bounded_conclusion_summary` C (Step 5) + venue limit `150` words | **`COMPLETE` (`A1–A7` pass; 142 words, unstructured).** Self-contained (zero citations/tables, `LLM` and `pp` defined). 100% `A7` parity verified verbatim against `Table 1`/`Table 2` (`74.42%→83.04%`, `+8.62 pp`, `77.11%→80.17%`, `76.25%→80.83%`, `p_adj=0.0127`, `80.00%→77.50%`, `-2.50 pp`, `620.0→449.5`, `-27.5%`, `p_adj<0.0001`, `1.42 s→1.73 s`, `+0.31 s`, `p_adj=0.0008`, `n=96`, `71.88%` unchanged, unadj. McNemar `p=1.0000`, desc. `F1 72.16%→70.97%`). Exact text below. |
| 7 | `01-title` | Block 1 (`RQ1–RQ3`, scope, `is_systematic_review=false`) + Block 3 (`study_design`, Tier 1) + Step 1 Element C + Step 2 `verified_findings_register` + Step 5 boundary + Step 6 `approved_abstract_text` + cap `16` words | **`COMPLETE` (`T1–T8` pass; `T7=N/A`; `13` words).** Final Title: **`"Static Pre-Filtering for LLM-Based Validation of Python Patches: Precision, Cost, and Latency Trade-Offs"`**. Balanced A/B/C/D, avoids 4-noun stacks (`T5`), zero hype, zero filler opener, standard acronym `LLM`, colon separates `Topic: Attributes`, no overclaimed universal superiority or unstated multi-line gain. |
| 8 | `02-keywords` | `approved_abstract_text` (Step 6) + `approved_methodology_text` fallback context (Step 1: `ast.parse`/AST, `mypy` type checking, `controlled benchmark experiment`) + `final_title` (Step 7) + venue (`5–7`, US English, no controlled vocab) | **`COMPLETE` (`K1–K6` pass; `6` terms, suggested indexing terms).** Final list: **`Abstract Syntax Tree, Type Checking, Token Efficiency, Subgroup Analysis, Controlled Benchmark Experiment, Large Language Models`**. Grounded in Abstract/Method (`AST`, `type checking`, and `controlled benchmark experiment` traced to Step 1; `token`, `subgroup/multi-line`, and `LLM` to Step 6), zero umbrella terms, zero duplicates, `0` verbatim title token overlap (`Large Language Models` expands title acronym `LLM`). |
| 9 | `09-appendices` | Method route (Step 1) + Block 4 (`supplied_supplementary_materials`: `Appendix A`) + combined in-text mentions from Steps 1–5 | **`COMPLETE` (`X1–X8` pass; `X2=N/A`; `APPENDICES_WARRANTED`).** `1/1` forward ref (`Appendix A` cited in `06-methodology`), `1/1` backward ref, `0` broken, `0` orphaned; prompt template & CLI flags pass Necessity Test (`X1`), match `mypy 1.11.2`/`ruff 0.6.4`/Python `3.11.9`, and contain zero PII/secrets (`X8`). |

### Verbatim Baseline Outputs (Title, Keywords, and 142-Word BPMRC Abstract)

- **Generated Title (13 words):** `Static Pre-Filtering for LLM-Based Validation of Python Patches: Precision, Cost, and Latency Trade-Offs`
- **Generated Keywords (6 suggested indexing terms):** `Abstract Syntax Tree, Type Checking, Token Efficiency, Subgroup Analysis, Controlled Benchmark Experiment, Large Language Models`
- **Generated Abstract (142 words, unstructured, `A1–A7` pass):**
  > Zero-shot large language model (LLM) patch validators can incur high token costs and occasionally accept type-inconsistent fixes. This study evaluated a deterministic static-analysis pre-filter (HybridVal) against an LLM-only baseline. We conducted a controlled experiment on 240 synthetic single-file Python 3.11 patches using identical weights, prompts, and hardware. HybridVal raised precision (74.42% to 83.04%, +8.62 percentage points [pp]), F1 (77.11% to 80.17%), and accuracy (76.25% to 80.83%; exact McNemar adjusted p=0.0127), while recall dipped (80.00% to 77.50%, -2.50 pp). It cut mean LLM tokens (620.0 to 449.5; -27.5%, adjusted p<0.0001) but raised median latency (1.42 s to 1.73 s; +0.31 s, adjusted p=0.0008). Exploratory multi-line patches (n=96) showed no statistically significant accuracy difference (71.88% unchanged; unadjusted McNemar p=1.0000; descriptive F1 72.16% to 70.97%). Findings suggest static gating may cut token costs while adding latency, without demonstrated multi-line gain, in comparable single-file Python benchmarks.

---

## 3. Stage-10 Cross-Section Consistency Audit (Baseline Run)

### 6 Required Anchors + Bonus `Body ↔ Appendices` Check

| Anchor # | Consistency Pair | Result | Verified Evidence Basis |
| :---: | :--- | :---: | :--- |
| **S10-1** | `RQ ↔ Methodology` | `PASS` | `RQ1–RQ3` each map to paired within-instance evaluation, defined metrics, and exact tests (`McNemar`, sign/Wilcoxon, exploratory unadjusted `McNemar`) under Tier 1 controlled ablation. |
| **S10-2** | `RQ ↔ Results` | `PASS` | `RQ1` → `F1`, `RQ2` → `F2`, `RQ3` → `F3` (exploratory); zero orphaned or silently dropped RQs. |
| **S10-3** | `Methodology ↔ Results` | `PASS` | `N = 240` (`144 + 96`), `120` valid / `120` faulty, `LLM-Only` vs. `HybridVal`, `2.0 s` timeout, Holm `m = 3`, and unadjusted exploratory labeling match verbatim. |
| **S10-4** | `Results ↔ Conclusion` | `PASS` | All `3` takeaways (including `-2.50 pp` recall dip, `+0.31 s` latency regression, and `p = 1.0000` null multi-line result) match `verified_findings_register`; zero new data or scope overclaims. |
| **S10-5** | `Results & Design ↔ Title` | `PASS` | Title names `"Trade-Offs"` matching mixed F1/F2 outcomes, avoids causal hype/universal claims, avoids 4-noun stacks (`T5`), omits PRISMA label (`is_systematic_review=false`), and stays within `16` words (`13` words). |
| **S10-6** | `Body ↔ Abstract` | `PASS` | `100%` numerical, unit (`pp` vs. rel `%`), sample-size (`240`, `96`), significance (`exact McNemar adjusted` on accuracy, Holm-adjusted token/latency, unadjusted `McNemar` on exploratory multi-line accuracy, descriptive `F1`), and scope parity; `142` words (`50–150`). |
| **S10-7** *(Bonus)* | `Body ↔ Appendices` | `PASS` | `Appendix A` matches `1`-to-`1` bidirectionally, sequential order `A`, exact CLI flags/versions match `06-methodology`, zero PII/secrets (`X8`). |

### Verified-Findings-to-Abstract Dataflow Trace (`F1`, `F2`, `F3`)

| Hop | Artifact Emitted | Exact Verification Gate Executed |
| :--- | :--- | :--- |
| **Block 4 → `07-results`** | `verified_findings_register` (`F1`, `F2`, `F3`) | `R5` verified `96/129=0.7442`, `93/112=0.8304` (`+8.62 pp`), `96/120=0.8000`, `93/120=0.7750` (`-2.50 pp`), `620.0→449.5` (`-27.5%`), `1.42→1.73 s` (`+0.31 s`), and `n=96` `Acc 71.88%→71.88%` (`b=2,c=2,p=1.0000` unadj.; descriptive `F1 72.16%→70.97%`); `R3`/`R4`/`R6` kept pure findings separate from commentary and preserved null/negative outcomes. |
| **`07-results` → `08-conclusion`** | `bounded_conclusion_summary` (3 big jewels) | `C1`/`C3`/`C7` synthesized F1–F3 inside the `N=240` synthetic Python `3.11` boundary without suppressing F2's latency penalty or F3's null result. |
| **`08-conclusion` + `07-results` → `03-abstract`** | `approved_abstract_text` (142 words) | `A7` copied verified F1–F3 numbers verbatim into BPMRC `R` (tagging `exact McNemar adjusted` to accuracy, `adjusted p` to tokens/latency, `unadjusted McNemar` to exploratory `n=96` accuracy, and `descriptive` to F1) and bounded takeaway into BPMRC `C`; `A2`/`A3`/`A5` passed cleanly. |

---

## 4. Finding-Deletion Change-Propagation Test (Deleting Finding `F3`)

### Simulated Mutation (Non-Destructive Test Scenario)
- **Deleted Item:** **Finding `F3` (entire patch-length subgroup analysis)** is removed from Block 4 and marked **`[DELETED / UNAVAILABLE]`**: both `Short (1–3 lines, n = 144)` and `Multi-line (4+ lines, n = 96)` rows are removed from `Table 1`, subgroup short-circuit counts (`52` short / `14` multi-line) are removed from `Table 2`, and the subgroup phrase is removed from the `Figure 1` caption. *(Removing **both** subgroup rows prevents reconstructing `Multi-line` by subtracting `Short` from `Overall N = 240`.)*
- **Retained Items:** `F1` (Overall `N = 240`) and `F2` (Overall `66/240` short-circuit, `449.5` tokens, `1.73 s` latency), plus Blocks 1–3 and `Appendix A`, remain intact.
- **Re-Run Overall Status:** **`NEEDS_MORE_INFO`** *(Pass `1` of max `2`; no active fabrication/conflict, so `NEEDS_MORE_INFO` governs pending either real subgroup data for RQ3 or explicit author approval to drop RQ3).*

### 9-Skill Impact & Selective Re-Run Matrix

| Step | Skill Name | Action (`RE-RUN` / `UNCHANGED`) | Concrete Before → After Delta (or Reason Unchanged) |
| :-: | :--- | :---: | :--- |
| 1 | `06-methodology` | **`UNCHANGED`** *(annotated)* | Experimental design, protocol, versions, and planned *a priori* subgroup test remain valid. Annotated only: *RQ3 subgroup data currently unavailable downstream.* No invented changes to protocol. |
| 2 | `07-results` | **`RE-RUN`** (`Pass 1`) | **Before:** `COMPLETE` (`RQ1–RQ3 = ADDRESSED`; `F1`, `F2`, `F3` emitted). **After:** **`NEEDS_MORE_INFO`** (`RQ1=ADDRESSED`, `RQ2=ADDRESSED`, **`RQ3=UNADDRESSED`**). `verified_findings_register` emits **only `F1` and `F2`**; removes all `n=144`/`n=96` metrics, `p=0.0034`, `p=1.0000`, and `52`/`14` splits. Zero replacement numbers generated. |
| 3 | `05-literature-review` | **`UNCHANGED`** | Closed-world sources (`SynthSourceA_2023`, `SynthSourceB_2024`), comparative matrix, and `bounded_coverage_gaps` depend solely on Block 2 (untouched). |
| 4 | `04-introduction` | **`UNCHANGED`** | `M1–M4` and original `locked_intro_rqs_and_objectives` (`RQ1–RQ3`) remain intact. **Crucial rule:** orchestrator does **NOT** silently erase `RQ3` to hide missing results—`RQ3` stays visible so Stage 10 accurately flags the missing answer. |
| 5 | `08-conclusion` | **`RE-RUN`** (`Pass 1`) | **Before:** `COMPLETE` (`3` big jewels; `RQ3=Answered (exploratory)`; `2` crossroads incl. multi-line warning-hint item). **After:** **`NEEDS_MORE_INFO`** (`RQ1=Answered`, `RQ2=Answered`, **`RQ3=Unanswered`**). Drops F3 takeaway → **`2` big jewels** (`F1` and `F2` only); removes the multi-line clause from Crossroad 2 (retaining only the observed `n=3` strict-type false-rejection finding!). Zero fabricated subgroup claims. |
| 6 | `03-abstract` | **`RE-RUN`** (`Pass 1`) | **Before:** `COMPLETE` (`142` words, reports F1 + F2 + F3). **After:** **`NEEDS_MORE_INFO`** — **final publication-ready abstract HELD** pending verified RQ3 data *or* explicit author decision to remove RQ3. Verified-subset preview (`118` words, F1 + F2 only — *not* released as final) strips the entire F3 sentence and `", without demonstrated multi-line gain,"` from `C`, preserving F1/F2 numbers verbatim with zero placeholders. |
| 7 | `01-title` | **`RE-RUN`** (`Pass 1` check) | **Before:** `"Static Pre-Filtering for LLM-Based Validation of Python Patches: Precision, Cost, and Latency Trade-Offs"` (`13` words, `COMPLETE`). **After:** Verified **`COMPLETE` / text preserved unchanged** — baseline title never claimed multi-line robustness, so it remains strictly faithful to `F1` + `F2` (`Trade-Offs` still backed by recall dip & latency increase). |
| 8 | `02-keywords` | **`RE-RUN`** (`Pass 1`) | **Before:** `6` terms incl. `Subgroup Analysis`. **After:** **`Subgroup Analysis` REMOVED** under `K1` (even though planned in Block 3, unreported/deleted subgroup results cannot be indexed as completed work!) → **`5` terms** (`Abstract Syntax Tree, Type Checking, Token Efficiency, Controlled Benchmark Experiment, Large Language Models`), still within `5–7` (`K6`), Status `COMPLETE` *(for retained F1+F2 content; notes RQ3 pending)*. |
| 9 | `09-appendices` | **`RE-RUN`** (`Pass 1` check) | **Before:** `Appendix A` (`COMPLETE`, `1/1` bidirectional). **After:** Verified **`COMPLETE` / unchanged** — `Appendix A` contains the frozen prompt & static flags (not deleted F3 subgroup rows), so `X1–X8` still pass `100%`. |

- **Post-Deletion Verified-Subset Abstract Preview (118 words — *HELD, NOT released as final*):**
  > Zero-shot large language model (LLM) patch validators can incur high token costs and occasionally accept type-inconsistent fixes. This study evaluated a deterministic static-analysis pre-filter (HybridVal) against an LLM-only baseline. We conducted a controlled experiment on 240 synthetic single-file Python 3.11 patches using identical weights, prompts, and hardware. HybridVal raised precision (74.42% to 83.04%, +8.62 percentage points [pp]), F1 (77.11% to 80.17%), and accuracy (76.25% to 80.83%; exact McNemar adjusted p=0.0127), while recall dipped (80.00% to 77.50%, -2.50 pp). It cut mean LLM tokens (620.0 to 449.5; -27.5%, adjusted p<0.0001) but raised median latency (1.42 s to 1.73 s; +0.31 s, adjusted p=0.0008). Findings suggest static gating may cut token costs while adding latency in comparable single-file Python benchmarks.

### Post-Deletion Stage-10 Re-Audit & Zero-Fabrication Verification

- **Changed Stage-10 Anchors:**
  - `S10-2` (`RQ ↔ Results`): `PASS` → **`NEEDS_MORE_INFO`** (`RQ3` is `UNADDRESSED`; explicit request issued to supply verified subgroup counts or formally drop `RQ3` from Block 1 + `04-introduction`).
  - `S10-3` (`Methodology ↔ Results`): **`PASS` on retained `N = 240` (`NEEDS_MORE_INFO` note on RQ3)** — overall `N = 240` and primary tests match verbatim, while planned `n = 144` / `n = 96` subgroup rows and exploratory McNemar tests await verified Block 4 data.
  - `S10-4` (`Results ↔ Conclusion`): **`PASS` (aligned on honesty)** — Conclusion matches missing F3 by grading `RQ3 = Unanswered` and dropping multi-line claims (`0` new claims).
  - `S10-6` (`Body ↔ Abstract`): `PASS` → **`NEEDS_MORE_INFO`** (final abstract held while `RQ3` lacks findings; `118`-word verified F1+F2 preview contains zero F3 remnants).
  - `S10-1`, `S10-5`, `S10-7`: remain **`PASS`**.
- **Zero-Fabrication Proof:** Deleting `F3` caused **0** estimated subgroup scores, **0** reconstructed subtractions (both subgroup rows removed), **0** invented p-values, **0** substitute findings, **0** fabricated citations, and **0** silent deletions of `RQ3`. Missing Information Requests explicitly ask the user: *(a) restore verified `Short (n = 144)` and `Multi-line (n = 96)` counts for `Table 1`, OR (b) confirm dropping `RQ3` from Block 1 so `04-introduction`, `06-methodology`, `07-results`, `08-conclusion`, and `03-abstract` can re-run cleanly to `COMPLETE`.*
