# Sample Research Input Package (`PyPatchEval-240` Synthetic Fixture)

> **Fixture Notice:** This self-contained study package is a **synthetic CS/AI/Software Engineering benchmark input** created solely to test [SKILL.md](./SKILL.md) (`00-master-paper-orchestrator`). No external real-world papers, DOIs, proprietary datasets, or personally identifiable records are cited or used. Every source summary (`[SynthSourceA_2023]`, `[SynthSourceB_2024]`), metric, and model identifier below is explicitly labeled as synthetic test input.

---

## Block 1 — Research Questions (`research_questions`)

- **Study Title Context (for domain framing only — no proposed title yet):** Evaluating a lightweight AST/type-checking static pre-filter combined with a zero-shot local LLM semantic validator (`HybridVal`) against an LLM-only baseline (`LLM-Only`) for Python regression patch validation.
- **Numbered Research Questions (`rq_list`):**
  - **RQ1 (Validation Precision & F1):** On the bounded `PyPatchEval-240` synthetic Python bug-fix benchmark (`N = 240` candidate patches), how does adding a deterministic static-analysis pre-filter (`HybridVal`) affect patch-validation precision, recall, F1 score, and overall paired correctness compared to an `LLM-Only` validator using the same base model and prompt?
  - **RQ2 (Token Cost & Latency Trade-off):** On the same `240` candidate patches, how does `HybridVal` compare to `LLM-Only` in mean total LLM tokens per patch and median end-to-end wall-clock validation latency (seconds per patch)?
  - **RQ3 (Patch-Length Subgroup Robustness):** Within `PyPatchEval-240`, how does `HybridVal` compare to `LLM-Only` in F1 score and paired correctness on the multi-line patch subgroup (`n = 96`, 4+ changed lines) versus the single-line/short patch subgroup (`n = 144`, 1–3 changed lines)?
- **Hypotheses:**
  - *H1 (RQ1):* Static pre-filtering will increase precision and overall paired correctness over `LLM-Only` by catching syntactic/type-invalid faulty patches before LLM scoring.
  - *H2 (RQ2):* Short-circuiting static failures will reduce mean total LLM tokens per patch relative to `LLM-Only`, with an empirically measured wall-clock latency trade-off.
  - *H3 (RQ3, exploratory):* Non-directional comparison between multi-line and short patch subgroups.
- **Study Scope & Context (`study_scope_and_context`):** Single-file Python `3.11` regression bug-fix candidates (`10–80` LOC, deterministic unit-test oracle, no external network I/O) in the synthetic `PyPatchEval-240` fixture (`N = 240` patches from `120` synthetic bug scenarios). Findings do not generalize automatically to multi-file repositories, other programming languages, or production pull requests.
- **Research Stage (`research_stage`):** `completed_empirical`
- **Systematic Review (`is_systematic_review`):** `false`
- **Topic Maturity (`topic_maturity`):** `moderately_mature`
- **Paper Structure Complexity (`paper_structure_complexity`):** `standard_imrad`

---

## Block 2 — Sources (`sources`)

- **Closed-World Source Summaries (`source_summaries`, 2 explicitly supplied synthetic records):**

| Citation Key | Authors / Year Label (Supplied) | Method / Design | Dataset / Sample & Size | Context / Assumptions | Metrics & Main Findings | Reported Limits | DOI / Venue |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SynthSourceA_2023` | Synthetic Supplied Record A (2023) | Deterministic AST + static type-check rules for automated patch triage (rule-based experiment) | `180` Java bug-fix candidate patches (single-module benchmarks) | Static analysis only; no LLM component; CPU-only execution | Precision `0.71`, Recall `0.64`; rejected several valid patches lacking syntactic errors or requiring semantic test reasoning | Java-only; no LLM baseline; no latency or token-cost reporting | None (synthetic supplied summary) |
| `SynthSourceB_2024` | Synthetic Supplied Record B (2024) | Zero-shot prompted decoder-only LLM validator classifying patches as valid/invalid | `150` Python bug-fix candidate patches (single-file functions) | No static pre-filter; single prompt pass; GPU inference | F1 `0.79`, mean `640` LLM tokens/patch; occasionally accepted type-inconsistent patches and incurred high per-patch inference token usage | No static pre-filter; no latency reporting; no patch-length subgroup breakdown | None (synthetic supplied summary) |

- **Grounded Topic & Importance Context (`topic_and_importance`):** Across the supplied synthetic summaries, automated patch triage balances syntactic/type soundness against semantic judgment: deterministic rules (`SynthSourceA_2023`) miss semantic correctness cues, while standalone zero-shot LLM validation (`SynthSourceB_2024`) incurs high token usage and still passes type-inconsistent patches. Whether pairing both stages lowers token usage and false positives without degrading recall or latency on Python patches—and whether behavior varies by patch length—remains unexamined across these two supplied sources.
- **Organization Mode (`organization_mode`):** `thematic`
- **PRISMA Details (`prisma_details`):** `Not applicable (is_systematic_review = false).`

---

## Block 3 — Methodology (`methodology`)

- **Study Design (`study_design`):** `controlled benchmark experiment` (paired within-instance ablation isolating the static-analysis pre-filter on identical patches, base model, prompt template, decoding config, and hardware — **Tier 1** causal attribution strictly bounded to this benchmark configuration).
- **Domain Type (`domain_type`):** `llm`
- **Population, Dataset & Sampling / Splitting (`population_dataset_sampling`):**
  - Source: Synthetic internal evaluation fixture `PyPatchEval-240` (`N = 240` candidate Python `3.11` patches generated across `120` distinct synthetic bug scenarios; exactly `2` patches per scenario: `1` functionally valid patch passing held-out oracle unit tests and `1` plausible-but-faulty patch failing ≥ 1 edge-case test). Balanced label counts: `120` valid (positive class), `120` faulty (negative class).
  - Subgroups defined *a priori* by diff size (changed lines): `short` (`1–3` changed lines, `n = 144`: `72` valid, `72` faulty) and `multi-line` (`4+` changed lines, `n = 96`: `48` valid, `48` faulty).
  - Eligibility & exclusions: Single-file functions (`10–80` LOC), deterministic unit-test oracle, zero external network I/O. Zero exclusions after fixture construction.
  - Splitting & leakage prevention: Strictly zero-shot inference (no training, validation, or fine-tuning split; all `240` patches form the fixed evaluation set). Patches deduplicated by AST-normalized SHA-256 hash (`0` duplicate pairs found) and grouped by scenario ID (`120` scenarios) for traceability. Contamination check: fixture was authored synthetically after the base model snapshot date, reducing direct memorization risk (residual limit: vendor pre-training corpus is not publicly inspectable).
- **Variables, Instruments & Environment (`variables_instruments_environment`):**
  - Independent variable: validator pipeline (`LLM-Only` vs. `HybridVal`).
  - Dependent variables: Precision, Recall, F1 (`valid` = positive class), binary accuracy, AST/type short-circuit rate (`%`), mean total LLM tokens/patch (prompt + completion), and median end-to-end wall-clock latency (seconds/patch, with IQR).
  - Control variables & LLM module specs: Identical base model identifier `synth-coder-7b-instruct-v2.1` (synthetic illustrative snapshot label `2025-02-01`, local `Q4_K_M` quantized weights served via `llama-cpp-python 0.3.6`), identical frozen prompt template (`Appendix A`), identical decoding (`temperature = 0.0`, `top_p = 1.0`, `max_tokens = 128`, `seed = 42`), grammar-constrained JSON output (`{"verdict": "VALID"|"INVALID", "reason": "..."}`), strict parser with `0` invalid outputs observed. No LLM-as-a-judge used (ground truth determined deterministically by oracle unit tests).
  - Static-analysis stage (`HybridVal` only): Python `3.11.9` stdlib `ast.parse`, `mypy 1.11.2` (`--strict --ignore-missing-imports`), and `ruff 0.6.4` (`--select E9,F821,F823,F841`) run on CPU with a `2.0 s` per-patch timeout (`Appendix A`).
  - Hardware & OS: Ubuntu `22.04.5 LTS`, AMD Ryzen 9 7900X (12-core CPU), `64 GB` DDR5 RAM, single NVIDIA RTX 4090 (`24 GB` VRAM), CUDA `12.4`, sequential single-worker execution (`batch_size = 1`).
- **Execution Protocol, Hyperparameters & Controls (`execution_protocol`):**
  - Execute `10` discarded warmup queries before timing.
  - Run `LLM-Only` and `HybridVal` sequentially over all `240` patches in identical deterministic order (`seed = 42`), with `3` timing repeats per patch (recording per-patch median latency across the `3` repeats, then reporting overall median and IQR).
  - `LLM-Only`: sends every patch directly to the LLM validator (`240/240` calls).
  - `HybridVal`: runs the static-analysis stage first; any syntax, undefined-name, or strict type error immediately outputs `INVALID` without calling the LLM (`0` LLM tokens); patches passing static checks invoke the identical LLM prompt and decoding parameters.
  - Budget parity note: `HybridVal` adds deterministic CPU static checks while calling the exact same LLM at most once per patch (never more LLM calls or tokens than `LLM-Only`). No hyperparameter tuning or prompt iteration was performed on `PyPatchEval-240`; both prompt and static flags were frozen prior to evaluation.
- **Statistical Analysis Pipeline & Metrics (`analysis_pipeline`):**
  - Classification metrics (`scikit-learn 1.5.2`, `valid` = positive class): `Precision = TP/(TP+FP)`, `Recall = TP/(TP+FN)`, `F1 = 2PR/(P+R)`, `Accuracy = (TP+TN)/N`. Reported alongside exact confusion-matrix counts (`TP`, `FP`, `FN`, `TN`) and both **percentage-point (pp)** and **relative (%)** deltas computed from unrounded ratios.
  - Primary hypothesis tests (`α = 0.05`, Holm-Bonferroni correction across `m = 3` primary tests):
    1. *RQ1 paired binary correctness concordance:* exact two-sided McNemar test (`scipy.stats.binomtest`, `scipy 1.14.1`) on discordant pairs `(b, c)`. (Precision, Recall, and F1 differences are reported as descriptive point estimates; no separate bootstrap CI or F1 p-value was computed in this fixture.)
    2. *RQ2 paired LLM tokens/patch:* exact two-sided sign test (`scipy.stats.binomtest`, `scipy 1.14.1`) on non-zero paired differences (`66` decreases, `0` increases; magnitude `|r| = |n+ − n−| / (n+ + n−) = 1.00`).
    3. *RQ2 paired latency/patch:* two-sided Wilcoxon signed-rank test (`scipy 1.14.1`, `N = 240` non-zero pairs, normal-approximation `z ≈ 3.54`, matched-pairs rank-biserial `r = (W+ − W−) / [N(N+1)/2] = 0.26`).
  - Exploratory subgroup tests (RQ3): exact two-sided McNemar tests reported unadjusted and explicitly labeled exploratory for both `multi-line` (`n = 96`) and `short` (`n = 144`) subgroups. Non-significant p-values are interpreted as *"no statistically significant difference observed"*, never as proof of zero effect or equivalence.
- **Validity, Reliability, Ethics & Bias (`validity_reliability_ethics`):**
  - *Mitigations performed:* identical model/prompt/seed/hardware, AST-hash deduplication, discarded warmup runs, `3` timing repeats, deterministic unit-test oracle (eliminating human/LLM-judge subjectivity), and Holm-Bonferroni adjustment for the `3` primary tests.
  - *Residual limitations:* synthetic single-file Python `3.11` tasks, single `7B` quantized model, cold-process `mypy` latency overhead, uninspectable private pre-training corpus, and absence of separate Precision/F1 bootstrap confidence intervals.
  - *Ethics & licensing:* `100%` synthetic code artifacts; zero human participants, zero PII, zero secrets, IRB exemption / not applicable; fixture released internally under MIT-style notice.

---

## Block 4 — Data & Results (`data_and_results`)

- **Primary Results Table (`Table 1` — Patch Validation Outcomes on `PyPatchEval-240`, `N = 240`, Synthetic Fixture):**

| Subset | Pipeline | `n` | `TP` | `FP` | `FN` | `TN` | Precision | Recall | F1 | Accuracy | Exact McNemar (`b`, `c`, unadj. `p`) |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| **Overall** | `LLM-Only` | 240 | 96 | 33 | 24 | 87 | 0.7442 (74.42%) | 0.8000 (80.00%) | 0.7711 (77.11%) | 0.7625 (76.25%) | Baseline |
| **Overall** | `HybridVal` | 240 | 93 | 19 | 27 | 101 | 0.8304 (83.04%) | 0.7750 (77.50%) | 0.8017 (80.17%) | 0.8083 (80.83%) | `b = 3, c = 14, p = 0.0127` (`p_adj = 0.0127`) |
| Short (`1–3` lines) | `LLM-Only` | 144 | 61 | 19 | 11 | 53 | 0.7625 (76.25%) | 0.8472 (84.72%) | 0.8026 (80.26%) | 0.7917 (79.17%) | Baseline |
| Short (`1–3` lines) | `HybridVal` | 144 | 60 | 7 | 12 | 65 | 0.8955 (89.55%) | 0.8333 (83.33%) | 0.8633 (86.33%) | 0.8681 (86.81%) | `b = 1, c = 12, p = 0.0034` *(exploratory)* |
| Multi-line (`4+` lines) | `LLM-Only` | 96 | 35 | 14 | 13 | 34 | 0.7143 (71.43%) | 0.7292 (72.92%) | 0.7216 (72.16%) | 0.7188 (71.88%) | Baseline |
| Multi-line (`4+` lines) | `HybridVal` | 96 | 33 | 12 | 15 | 36 | 0.7333 (73.33%) | 0.6875 (68.75%) | 0.7097 (70.97%) | 0.7188 (71.88%) | `b = 2, c = 2, p = 1.0000` *(exploratory)* |

*Note on Table 1:* `b` = patches correctly classified by `LLM-Only` and misclassified by `HybridVal`; `c` = patches misclassified by `LLM-Only` and correctly classified by `HybridVal`. All deltas below are computed from unrounded integer counts.

- **Efficiency & Cost Table (`Table 2` — Token Usage & Latency on `PyPatchEval-240`, `N = 240`, Synthetic Fixture):**

| Metric | `LLM-Only` | `HybridVal` | Delta (`HybridVal − LLM-Only`) | Test Result (`α = 0.05`, Holm `m = 3`) |
| :--- | :--- | :--- | :--- | :--- |
| Static short-circuit rate | `0 / 240` (0.0%) | `66 / 240` (27.5%: `52` short [`51` faulty, `1` valid], `14` multi-line [`12` faulty, `2` valid]) | `+66` patches (`+27.5 pp`) | Descriptive |
| LLM invocations | `240 / 240` (100.0%) | `174 / 240` (72.5%) | `-66` calls (`-27.5%` rel.) | Descriptive |
| Mean LLM tokens / patch | `620.0` | `449.5` | `-170.5` tokens (`-27.5%` rel.) | Exact two-sided sign test (`66` decreases, `0` increases, `p = 2.71e-20`, `p_adj < 0.0001`, `|r| = 1.00`) |
| Median wall-clock latency / patch | `1.42 s` (IQR `1.28–1.59 s`) | `1.73 s` (IQR `0.41–2.04 s`) | `+0.31 s` (`+21.83%` rel. slower at median) | Wilcoxon signed-rank (`N = 240` non-zero pairs, `p = 0.0004`, `p_adj = 0.0008`, `r = 0.26`, unfavorable increase; heavy right tail from CPU `mypy` overhead) |

- **Figure Caption Supplied (`Figure 1`):** *"Figure 1: Overall and patch-length subgroup F1 comparison and end-to-end latency IQR for `LLM-Only` vs. `HybridVal` on `PyPatchEval-240` (`N = 240`). Note: short-circuited patches (`n = 66`) completed on CPU in ~`0.38 s`, while LLM-evaluated patches (`n = 174`) paid both static-analysis CPU overhead and GPU inference, yielding overall median latency `1.73 s` vs. `1.42 s`."* *(Text caption only; no binary plot image attached — do not claim visual inspection of plot axes.)*
- **Three Distinct Concrete Findings (`verified_findings`):**
  - **F1 — Primary Metric Gain (RQ1, Positive):** Across `N = 240` patches, `HybridVal` increased precision from `74.42%` (`96/129`) to `83.04%` (`93/112`) (`+8.62 pp`, `+11.58%` relative), increased F1 from `77.11%` to `80.17%` (`+3.06 pp`, `+3.97%` relative), and increased overall accuracy from `76.25%` to `80.83%` (`+4.58 pp`), with exact two-sided McNemar `b = 3, c = 14, p = 0.0127` (`p_adj = 0.0127`). Recall dipped modestly from `80.00%` (`96/120`) to `77.50%` (`93/120`) (`-2.50 pp`) due to `3` valid patches rejected by strict static checks.
  - **F2 — Token Cost vs. Latency Trade-off (RQ2, Mixed Trade-off):** Static pre-filtering short-circuited `66/240` patches (`27.5%`), reducing mean LLM tokens per patch from `620.0` to `449.5` (`-170.5` tokens/patch, `-27.5%` relative; `p_adj < 0.0001`). However, median end-to-end latency **increased** from `1.42 s` (IQR `1.28–1.59 s`) to `1.73 s` (IQR `0.41–2.04 s`) (`+0.31 s`, `+21.83%` slower; Wilcoxon `p = 0.0004`, `p_adj = 0.0008`, rank-biserial `r = 0.26`), creating a concrete token-cost versus wall-clock-latency trade-off.
  - **F3 — Null Multi-Line Subgroup Finding (RQ3, Negative / Non-Significant):** While exploratory short-patch accuracy improved (`n = 144`: F1 `80.26% → 86.33%`, `+6.07 pp`; McNemar `b = 1, c = 12, p = 0.0034` unadj.), **multi-line patches (`n = 96`, 4+ changed lines) showed no statistically significant paired difference**: F1 moved slightly downward from `72.16%` to `70.97%` (`-1.20 pp`, `-1.66%` relative; `2` valid patches falsely rejected, `2` faulty patches newly caught; exact McNemar `b = 2, c = 2, p = 1.0000` unadj.; accuracy unchanged at `71.88%`).
- **Primary Source Note (`primary_source_note`):** `Table 1`, `Table 2`, and `Figure 1` caption are mutually synchronized primary records from the synthetic fixture; integer confusion-matrix counts in `Table 1` are authoritative for unrounded ratio deltas.
- **Study Limitations (`study_limitations`):**
  1. Single synthetic benchmark (`N = 240` single-file Python `3.11` patches, `120` scenarios); not tested on multi-file repositories, other languages, or real-world pull requests.
  2. Single `7B` quantized model (`synth-coder-7b-instruct-v2.1`, `Q4_K_M`) and one strict `mypy`/`ruff` rule configuration; recall trade-off (`-2.50 pp`) reflects strict `--strict` type checking flagging `3` oracle-valid patches.
  3. Per-patch subprocess execution of `mypy` contributed CPU latency overhead (`+0.31 s` median); persistent daemon caching was not tested.
  4. Descriptive Precision/Recall/F1 deltas lack bootstrap confidence intervals; private vendor pre-training corpus cannot be audited directly.
- **Discovered Crossroads (`discovered_crossroads`):**
  1. *Bimodal latency vs. token savings:* Short-circuited patches (`n = 66`) ran faster on CPU (`~0.38 s`), yet `72.5%` of patches paid stacked static + LLM latency (`+0.31 s` median). Investigating persistent `mypy` daemon execution or conditional fast-path AST-only gating directly addresses the latency regression observed here.
  2. *Strict-type false rejections on valid patches (`n = 3`) and zero net gain on multi-line patches (`n = 96`):* Routing static warnings as *contextual hints* to the LLM rather than hard-rejecting patches warrants testing on multi-line semantic bugs.
- **Supplied Supplementary Materials (`supplied_supplementary_materials`):**
  - **`Appendix A` — Frozen LLM Validator Prompt Template and Static-Analysis Rule Configuration** (`type`: config/prompt template; `content_status`: COMPLETE & SUPPLIED below; `privacy_licensing_note`: zero PII, zero API keys, zero credentials, synthetic MIT-licensed fixture):
    - *System prompt:* `"You are a deterministic Python patch validator. Return strictly JSON: {\"verdict\": \"VALID\" or \"INVALID\", \"reason\": \"<short technical reason>\"}."`
    - *User prompt template:* `"Original function:\n{orig_code}\n\nBug report:\n{bug_desc}\n\nCandidate patch:\n{patch_diff}\n\nDetermine whether the candidate patch resolves the bug without introducing runtime or logic errors."`
    - *Static-analysis stage commands (`HybridVal` only):* (1) `ast.parse(patched_source)` under Python `3.11.9`; (2) `mypy --strict --ignore-missing-imports <tmp_file>` (`mypy 1.11.2`); (3) `ruff check --select E9,F821,F823,F841 <tmp_file>` (`ruff 0.6.4`); timeout `2.0 s` per patch.

---

## Optional Block — Venue Constraints (`venue_constraints`)

- `title_word_limit`: `16` words (default `10–16` guideline)
- `abstract_word_limit`: `150` words (default `50–150` range, unstructured prose)
- `keyword_count_range`: `5–7` keywords
- `target_database_or_venue`: IEEE / ACM-style CS/SE venue (US English spelling)
- `venue_appendix_policy`: Inline sequential `Appendix A, B, ...`
- `include_graphical_abstract_note`: `false`
- `controlled_vocabulary`: `None` (label keywords as *suggested indexing terms*)
