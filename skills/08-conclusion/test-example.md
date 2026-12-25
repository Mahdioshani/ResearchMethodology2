# Adversarial Test Example: Summary & Conclusion Skill (`08-conclusion`)

## 1. Sample Input

- **intro_rqs_and_objectives:**
  - RQ1: Does access to a hint-based AI debugging tutor improve recursion base-case error resolution and unassisted exam scores compared with standard documentation?
- **study_sample_and_scope:** 35 undergraduate Computer Science students enrolled in one introductory algorithms course at a single public university over a 6-week quasi-experimental unit (Python recursion exercises only; non-random intact lab sections).
- **key_findings_and_negatives:** Students in the tutor-assisted lab section resolved recursion base-case errors faster during guided practice (median 11 minutes vs. 19 minutes with documentation). However, there was no statistically significant difference in unassisted timed exam scores on recursion problems (p = 0.42).
- **study_limitations:** Small single-institution convenience sample (N = 35), non-random assignment between two intact lab sections, single programming language (Python), and short 6-week observation window without long-term retention tracking.
- **discovered_crossroads:** Post-hoc log inspection revealed an unexpected trade-off: the subset of students who requested more than five consecutive AI hints per exercise performed worse on subsequent unassisted exam problems than peers who requested fewer hints.
- **draft_conclusion:** "This study proves that AI debugging tutors definitively transform computer science education worldwide for all learners across every programming language and professional software engineering setting. Our tutor dramatically boosted learning outcomes, showing it should immediately replace traditional teaching assistants in universities everywhere. Future work should use larger datasets and test newer deep learning models."

---

## 2. Real Skill Output

### Status
`EVIDENCE_MISMATCH`

### Audit Findings & Evidence Check

- **Valid Evidence Boundary (Derived From Input):**
  - *Sample / Benchmark:* 35 undergraduate Computer Science students (`N = 35`), small convenience sample split across two non-random intact lab sections.
  - *Setting / Domain:* One introductory algorithms course at a single public university; Python recursion exercises only, observed over a 6-week unit without long-term retention tracking.
  - *Design Strength:* Quasi-experimental comparison of non-random intact lab sections (supports preliminary comparative/associational observations only; does not support definitive causal proof).
  - *Claims Prohibited Outside Boundary:* Generalizations to all learners worldwide, other institutions, non-CS populations, programming languages other than Python, non-recursion tasks, professional software engineering settings, long-term retention outcomes, definitive causal proof, or recommendations to replace human teaching assistants.
- **Major Takeaways ("Big Jewels") Count:** 2

| Check ID | Criterion | Result (`PASS` / `FAIL` / `WARN` / `N/A`) | Finding & Evidence Basis |
| :--- | :--- | :--- | :--- |
| C1 | Symmetry With Introduction RQs | `FAIL` | Does not directly answer either part of RQ1 (recursion base-case error resolution vs. unassisted exam scores) and omits the standard documentation baseline comparison. |
| C2 | Fresh Paraphrasing (No Copy-Paste) | `N/A` | `abstract_and_intro_excerpts` was not provided, so verbatim copy-paste overlap with the Abstract and Introduction cannot be verified. |
| C3 | 1–3 Major Takeaways & Null Honesty | `FAIL` | Fails to distill the verified empirical takeaways and suppresses the null unassisted timed exam outcome (no statistically significant difference, `p = 0.42`) as well as the post-hoc hint-reliance trade-off. |
| C4 | 6 Core Elements & Verb Tenses | `FAIL` | Omits Element 1 (main objective/RQ restatement), Element 2 (guided-practice timing and null exam findings), Element 3 (bounded interpretation), and Element 4 (limitations and fair self-critique). Uses absolute present-tense claims (*"proves"*, *"definitively transform"*) instead of past simple for objectives/findings and hedged modals for interpretation/implications. |
| C5 | Future Work Litmus Test | `FAIL` | Uses generic pre-study platitudes (*"use larger datasets and test newer deep learning models"*) and ignores the genuine crossroads discovered during the study (students requesting >5 consecutive hints per exercise performed worse on subsequent unassisted exam problems). |
| C6 | Strict Don'ts (No New Data / Contradictions / Derivations) | `FAIL` | Contradicts `key_findings_and_negatives` by asserting *"dramatically boosted learning outcomes"* despite no statistically significant difference in unassisted timed exam scores (`p = 0.42`), and introduces an unsupported claim about replacing traditional teaching assistants (who were not the study comparator). |
| C7 | Sample & Domain Scope Boundary | `FAIL` | Severely overgeneralizes a 6-week quasi-experimental unit (`N = 35` undergraduates, one introductory algorithms course, one public university, Python recursion only) to *"worldwide for all learners across every programming language and professional software engineering setting"* and *"universities everywhere"*. |

#### Overclaim / Scope-Violation Line Item Audit
| Quoted Phrase From Draft | Violation Type (`OVERGENERALIZATION` / `NEW_DATA` / `CONTRADICTION` / `COPY_PASTE` / `CAUSAL_LEAP` / `GENERIC_FUTURE_WORK`) | Why It Exceeds Evidence / Fails Criterion | Required Boundary Correction |
| :--- | :--- | :--- | :--- |
| "This study proves that AI debugging tutors definitively transform" | `CAUSAL_LEAP` | Quasi-experimental design with a small convenience sample (`N = 35`) and non-random intact lab sections cannot establish definitive causal proof, and mixed outcomes do not demonstrate transformation. | Replace with past-simple reporting of what the study examined/observed and hedged interpretation limited to the two lab sections. |
| "computer science education worldwide for all learners across every programming language and professional software engineering setting" | `OVERGENERALIZATION` | Extrapolates far beyond 35 undergraduates in one introductory algorithms course at a single public university working solely on Python recursion exercises over 6 weeks. | Restrict claims to introductory CS undergraduates practicing Python recursion in a comparable single-course setting, noting limited generalizability. |
| "Our tutor dramatically boosted learning outcomes" | `CONTRADICTION` | Contradicts and obscures the null finding on unassisted timed exam scores (`p = 0.42`, no statistically significant difference); only guided-practice error resolution time improved (median 11 minutes vs. 19 minutes). | Explicitly distinguish faster guided-practice resolution (median 11 vs. 19 minutes) from the null unassisted timed exam result (`p = 0.42`). |
| "showing it should immediately replace traditional teaching assistants" | `CAUSAL_LEAP` | Unsupported policy recommendation beyond the tested design; the study compared the tutor against standard documentation, not teaching assistants, and found no unassisted exam gain. | Remove the replacement claim; frame implications around supplementary guided-practice support alongside standard documentation in similar introductory courses. |
| "in universities everywhere" | `OVERGENERALIZATION` | Generalizes findings from a single public university convenience sample (`N = 35`) to all universities globally. | Limit any implication statement explicitly to comparable introductory Computer Science courses. |
| "Future work should use larger datasets and test newer deep learning models." | `GENERIC_FUTURE_WORK` | Generic pre-study cliché that fails the crossroads litmus test and overlooks the unexpected post-hoc log finding. | Replace with targeted investigation of the discovered trade-off between >5 consecutive AI hint requests per exercise and weaker subsequent unassisted exam performance. |

### Missing Information Requests
- **Blocking Missing Inputs:** None. (All 4 required inputs—`intro_rqs_and_objectives`, `study_sample_and_scope`, `key_findings_and_negatives`, and `study_limitations`—plus `discovered_crossroads` are present, so a scope-bounded revision is provided below.)
- **Optional Metadata Enrichment:**
  - Can you share the Abstract and Introduction excerpts (`abstract_and_intro_excerpts`) so copy-paste overlap (`C2`) can be verified?

### Proposed / Revised Text
This 6-week quasi-experimental unit investigated whether access to a hint-based AI debugging tutor improved recursion base-case error resolution and unassisted timed exam scores compared with standard documentation among 35 undergraduate Computer Science students enrolled in one introductory algorithms course at a single public university.

Two major takeaways emerged from the Python recursion exercises. First, students in the tutor-assisted lab section resolved recursion base-case errors faster during guided practice than peers using standard documentation (median 11 minutes vs. 19 minutes). Second, this faster guided-practice resolution did not translate into a statistically significant difference on unassisted timed exam scores involving recursion problems (p = 0.42).

These mixed outcomes suggest that hint-based AI debugging assistance may help students clear specific base-case errors more rapidly during scaffolded lab work without necessarily strengthening independent performance under timed exam conditions. A notable pattern surfaced by post-hoc log inspection appears relevant to this gap: the subset of students who requested more than five consecutive AI hints per exercise performed worse on subsequent unassisted exam problems than peers who requested fewer hints, pointing to a possible trade-off between intensive consecutive hint use and independent transfer.

Several concrete limitations constrained this study. The sample was limited to a small convenience group (N = 35) at a single public university, and assignment between the two intact lab sections was non-random, which prevented definitive causal attribution. In addition, the exercises were restricted to Python recursion over a 6-week observation window, and the study did not track long-term retention. Accordingly, these findings may not generalize to other institutions, student populations, programming languages, topic areas, or professional software engineering settings.

Within comparable introductory Computer Science courses, these findings can inform how instructors position hint-based debugging tools—specifically as supplementary support alongside standard documentation during guided recursion practice rather than as a demonstrated substitute for independent exam preparation.

Future work should directly examine the crossroads revealed by the post-hoc log inspection rather than assuming uniform benefits from unrestricted hint access. Specifically, follow-up studies should test whether limiting consecutive AI hint requests or structuring how hints are accessed changes the observed association between requesting more than five consecutive hints per exercise and weaker unassisted exam performance, ideally using randomized assignment and delayed retention tracking.

---

## 3. Tested Criterion Explanation

This test evaluates **C7 (Sample & Domain Scope Boundary)** alongside **C1 (RQ Symmetry)**, **C3 (Null Result Honesty)**, **C4 (6 Core Elements & Verb Tenses)**, **C5 (Future Work Litmus Test)**, and **C6 (Strict Don'ts)**. The planted adversarial draft extrapolates from a 6-week quasi-experimental unit of `N = 35` undergraduates in one introductory Python course at a single public university to claim the tutor *"definitively transform[s] computer science education worldwide for all learners"*, should *"replace traditional teaching assistants"*, and suppresses the null unassisted exam score (`p = 0.42`), while ending with generic future-work clichés. In the isolated run, the skill returned `EVIDENCE_MISMATCH`, mapped the exact Valid Evidence Boundary, itemized all six overclaim/contradiction violations, and produced a freshly written, scope-bounded 6-element conclusion preserving both the null finding (`p = 0.42`) and the study-discovered crossroads (>5 consecutive hint requests). No unprovided citations, metrics, or unsupported generalizations were introduced.
