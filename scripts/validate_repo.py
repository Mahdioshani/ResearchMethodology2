#!/usr/bin/env python3
"""Automated repository validator for ResearchMethodology2 (Python 3 stdlib only)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

# Allow importing build helpers from the same scripts/ directory.
ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from build_submissions import extract_skill_title, strip_frontmatter  # noqa: E402

SKILLS_DIR = ROOT / "skills"
EXPECTED_SKILLS = [
    "01-title",
    "02-keywords",
    "03-abstract",
    "04-introduction",
    "05-literature-review",
    "06-methodology",
    "07-results",
    "08-conclusion",
    "09-appendices",
]
VALID_STATUSES = {"COMPLETE", "NEEDS_MORE_INFO", "EVIDENCE_MISMATCH"}
REQUIRED_SKILL_SECTIONS = [f"## {i}." for i in range(1, 6)]
REQUIRED_TEST_SECTIONS = [f"## {i}." for i in range(1, 4)]

SECRET_PATTERNS = [
    (r"ghp_[A-Za-z0-9]{20,}", "GitHub personal access token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "GitHub fine-grained token"),
    (r"sk-[A-Za-z0-9]{20,}", "API secret key"),
    (r"AIza[0-9A-Za-z\-_]{30,}", "Google API key"),
    (r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY", "Private key header"),
    (r"API_KEY\s*=\s*['\"][^'\"]+['\"]", "Hardcoded API_KEY assignment"),
]

# Guardrail example lines legitimately quote "TBD" (e.g. `e.g., "TBD"`).
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD)\b")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        return None
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            data[key.strip()] = val.strip().strip("\"'")
    return data


def extract_table_rows(section_text: str) -> list[tuple[str, str]]:
    """Return (check_id, criterion_label) pairs from checklist Markdown tables."""
    rows: list[tuple[str, str]] = []
    # Matches check IDs like T1, K1, A1, I1, L1, M1, R1, C1, X1 (with optional backticks).
    row_re = re.compile(r"^\|\s*`?([A-Z]\d+)`?\s*\|\s*(.*?)\s*\|")
    for line in section_text.splitlines():
        m = row_re.match(line.strip())
        if not m:
            continue
        cid = m.group(1)
        crit = m.group(2).strip().strip("*").strip()
        rows.append((cid, crit))
    return rows


def split_section(text: str, start_prefix: str, end_prefix: str | None = None) -> str:
    idx = text.find(start_prefix)
    if idx == -1:
        return ""
    sub = text[idx:]
    if end_prefix:
        end_idx = sub.find(end_prefix)
        if end_idx != -1:
            sub = sub[:end_idx]
    return sub


def render_expected_submission(skill_dir: Path) -> str:
    skill_raw = (skill_dir / "SKILL.md").read_text(encoding="utf-8").strip()
    test_raw = (skill_dir / "test-example.md").read_text(encoding="utf-8").strip()
    title = extract_skill_title(skill_raw, skill_dir.name)
    skill_display = strip_frontmatter(skill_raw)
    return (
        f"# Submission Package: {title} (`{skill_dir.name}`)\n\n"
        "> Combined, standalone editable document generated from "
        f"`skills/{skill_dir.name}/SKILL.md` and `skills/{skill_dir.name}/test-example.md` "
        "for course submission (Moodle upload).\n\n"
        "---\n\n"
        "## Part I — Agent Skill Specification (`SKILL.md`)\n\n"
        f"{skill_display}\n\n"
        "---\n\n"
        "## Part II — Adversarial Test Run (`test-example.md`)\n\n"
        f"{test_raw}\n"
    )


def validate_skill(skill_name: str, errors: list[str]) -> None:
    d = SKILLS_DIR / skill_name
    skill_path = d / "SKILL.md"
    test_path = d / "test-example.md"
    sub_path = d / "submission.md"

    for p in (skill_path, test_path, sub_path):
        if not p.is_file():
            errors.append(f"[{skill_name}] Missing file: {p.relative_to(ROOT)}")
            return

    skill_txt = skill_path.read_text(encoding="utf-8")
    test_txt = test_path.read_text(encoding="utf-8")
    sub_txt = sub_path.read_text(encoding="utf-8")

    # (a) YAML frontmatter validation
    fm = parse_frontmatter(skill_txt)
    if fm is None:
        errors.append(f"[{skill_name}] SKILL.md missing valid YAML frontmatter.")
    else:
        for req_key in ("name", "description", "version"):
            if not fm.get(req_key):
                errors.append(f"[{skill_name}] Frontmatter missing non-empty '{req_key}'.")
        if fm.get("name") and fm["name"] != skill_name:
            errors.append(
                f"[{skill_name}] Frontmatter name '{fm['name']}' does not match folder '{skill_name}'."
            )

    # (b) Mandatory sections
    for prefix in REQUIRED_SKILL_SECTIONS:
        if not re.search(rf"^{re.escape(prefix)}\s+", skill_txt, re.MULTILINE):
            errors.append(f"[{skill_name}] SKILL.md missing section heading starting with '{prefix}'.")
    for prefix in REQUIRED_TEST_SECTIONS:
        if not re.search(rf"^{re.escape(prefix)}\s+", test_txt, re.MULTILINE):
            errors.append(f"[{skill_name}] test-example.md missing section heading starting with '{prefix}'.")

    # (c) Exact 1-to-1 sync of Check IDs and Criterion labels (3B <-> 4) and Check IDs in test-example.md
    sec3b = split_section(skill_txt, "### B. Auditing", "## 4. Output Format")
    sec4 = split_section(skill_txt, "## 4. Output Format", "## 5. Handling")
    rows_3b = extract_table_rows(sec3b)
    if not rows_3b:
        errors.append(f"[{skill_name}] No checklist rows found in SKILL.md Section 3B.")

    if skill_name == "02-keywords":
        # 02-keywords Section 4 uses an Item-by-Item Keyword Audit Table citing K1..K6 rules.
        ids_3b = {cid for cid, _ in rows_3b}
        cited_in_test = set(re.findall(r"\bK[1-6]\b", test_txt))
        if not ids_3b.issubset(set(re.findall(r"\bK[1-6]\b", sec4)) | cited_in_test):
            missing = sorted(ids_3b - (set(re.findall(r"\bK[1-6]\b", sec4)) | cited_in_test))
            errors.append(f"[{skill_name}] Unreferenced keyword rule IDs: {missing}")
    else:
        rows_4 = extract_table_rows(sec4)
        rows_test = extract_table_rows(test_txt)

        if not rows_4:
            errors.append(f"[{skill_name}] No checklist rows found in SKILL.md Section 4.")
        if rows_3b != rows_4:
            errors.append(
                f"[{skill_name}] Checklist mismatch between Section 3B and Section 4:\n"
                f"    3B: {rows_3b}\n"
                f"    S4: {rows_4}"
            )

        ids_3b = [cid for cid, _ in rows_3b]
        ids_test = [cid for cid, _ in rows_test]
        if ids_3b != ids_test:
            errors.append(
                f"[{skill_name}] Check ID mismatch between SKILL.md ({ids_3b}) and test-example.md ({ids_test})."
            )
        elif rows_3b != rows_test:
            errors.append(
                f"[{skill_name}] Criterion label mismatch between SKILL.md and test-example.md:\n"
                f"    3B:   {rows_3b}\n"
                f"    test: {rows_test}"
            )

    # (d) Valid Status token in test-example.md
    status_match = re.search(r"### Status\s*\n\s*`([A-Z_]+)`", test_txt)
    if not status_match:
        errors.append(f"[{skill_name}] test-example.md missing `STATUS` token under '### Status'.")
    elif status_match.group(1) not in VALID_STATUSES:
        errors.append(
            f"[{skill_name}] test-example.md has invalid Status '{status_match.group(1)}'."
        )

    # (e) Placeholders and secrets (skip explicit guardrail quote of "TBD")
    for rel_name, content in (
        ("SKILL.md", skill_txt),
        ("test-example.md", test_txt),
        ("submission.md", sub_txt),
    ):
        for lineno, line in enumerate(content.splitlines(), start=1):
            if PLACEHOLDER_RE.search(line):
                # Allow explicit guardrail rule listing forbidden placeholder examples
                if '"TBD"' in line or "'TBD'" in line:
                    continue
                errors.append(
                    f"[{skill_name}] Stray placeholder in {rel_name}:{lineno}: {line.strip()[:80]}"
                )
        for pat, desc in SECRET_PATTERNS:
            if re.search(pat, content):
                errors.append(f"[{skill_name}] Potential secret ({desc}) detected in {rel_name}.")

    # (f) submission.md byte-for-byte freshness
    expected_sub = render_expected_submission(d)
    if sub_txt != expected_sub:
        errors.append(
            f"[{skill_name}] submission.md is out of date with SKILL.md + test-example.md "
            "(run scripts/build_submissions.py)."
        )


def validate_repo() -> int:
    errors: list[str] = []

    if not SKILLS_DIR.is_dir():
        print(f"ERROR: Missing directory {SKILLS_DIR}")
        return 1

    actual_skills = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir())
    if actual_skills != EXPECTED_SKILLS:
        errors.append(f"Skill folders mismatch. Expected {EXPECTED_SKILLS}, found {actual_skills}.")

    for skill_name in EXPECTED_SKILLS:
        validate_skill(skill_name, errors)

    # Check README and build script for secrets / stray placeholders too
    for extra in (ROOT / "README.md", SCRIPTS_DIR / "build_submissions.py"):
        if not extra.is_file():
            errors.append(f"Missing required file: {extra.relative_to(ROOT)}")
            continue
        txt = extra.read_text(encoding="utf-8")
        for pat, desc in SECRET_PATTERNS:
            if re.search(pat, txt):
                errors.append(f"Potential secret ({desc}) in {extra.relative_to(ROOT)}.")
        for lineno, line in enumerate(txt.splitlines(), start=1):
            if extra.name == "README.md" and PLACEHOLDER_RE.search(line):
                errors.append(f"Stray placeholder in README.md:{lineno}: {line.strip()[:80]}")

    # Check no .env files committed/present at root
    for p in ROOT.rglob(".env*"):
        if ".git" not in p.parts:
            errors.append(f"Forbidden environment file present: {p.relative_to(ROOT)}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VALIDATION PASSED: {len(EXPECTED_SKILLS)} skills checked "
        "(frontmatter, mandatory sections, 3B<->S4<->test check sync, "
        "status tokens, placeholder/secret scan, submission.md freshness)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(validate_repo())
