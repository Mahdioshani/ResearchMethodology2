#!/usr/bin/env python3
"""Validate master-skill/ and build the local Moodle submission ZIP (stdlib only)."""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER_DIR = ROOT / "master-skill"
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"
OUTPUT_ZIP = DIST_DIR / "master-skill-submission.zip"

REQUIRED_MASTER_FILES = [
    "README.md",
    "SKILL.md",
    "EXECUTION_GUIDE.md",
    "sample-input.md",
    "test-run-report.md",
]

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

SECRET_PATTERNS = [
    (r"ghp_[A-Za-z0-9]{20,}", "GitHub personal access token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "GitHub fine-grained token"),
    (r"sk-[A-Za-z0-9]{20,}", "API secret key"),
    (r"AIza[0-9A-Za-z\-_]{30,}", "Google API key"),
    (r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY", "Private key header"),
    (r"API_KEY\s*=\s*['\"][^'\"]+['\"]", "Hardcoded API_KEY assignment"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key ID"),
]

PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD)\b")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_links(md_path: Path, errors: list[str]) -> int:
    """Validate that every relative Markdown link resolves to an existing repo file."""
    text = md_path.read_text(encoding="utf-8")
    checked = 0
    for match in MD_LINK_RE.finditer(text):
        raw_target = match.group(1).strip()
        if not raw_target or raw_target.startswith("#"):
            continue
        if re.match(r"^(?:https?|mailto|ftp):", raw_target, re.IGNORECASE):
            continue
        # Strip optional title and anchor fragment.
        target = raw_target.split()[0].split("#", 1)[0]
        if not target:
            continue
        checked += 1
        resolved = (md_path.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(
                f"[{md_path.relative_to(ROOT)}] Link escapes repository root: '{raw_target}'"
            )
            continue
        if not resolved.exists():
            errors.append(
                f"[{md_path.relative_to(ROOT)}] Broken relative link: '{raw_target}' "
                f"(resolved to '{resolved}')"
            )
    return checked


def check_secrets_and_placeholders(
    path: Path, errors: list[str], *, check_placeholders: bool = True
) -> None:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    for pat, desc in SECRET_PATTERNS:
        if re.search(pat, text):
            errors.append(f"[{rel}] Potential secret ({desc}) detected.")
    if check_placeholders:
        for lineno, line in enumerate(text.splitlines(), start=1):
            if PLACEHOLDER_RE.search(line):
                errors.append(f"[{rel}:{lineno}] Stray placeholder detected: {line.strip()[:80]}")


def check_test_run_report(report_path: Path, errors: list[str]) -> None:
    text = report_path.read_text(encoding="utf-8")
    # Locate Section 2 execution table and verify all 9 skill names appear as rows.
    sec2_match = re.search(
        r"##\s*2\.\s*9-Skill Execution Trace Table(.*?)(?=^##\s*3\.|\Z)",
        text,
        re.DOTALL | re.MULTILINE,
    )
    if not sec2_match:
        errors.append("[master-skill/test-run-report.md] Missing Section 2 execution trace table.")
    else:
        sec2 = sec2_match.group(1)
        row_skills: list[str] = []
        for line in sec2.splitlines():
            m = re.match(r"^\|\s*\d+\s*\|\s*`?(\d{2}-[a-z-]+)`?\s*\|", line.strip())
            if m:
                row_skills.append(m.group(1))
        if len(row_skills) != 9:
            errors.append(
                "[master-skill/test-run-report.md] Execution table must have exactly 9 rows; "
                f"found {len(row_skills)}: {row_skills}"
            )
        missing_skills = [s for s in EXPECTED_SKILLS if s not in row_skills]
        if missing_skills:
            errors.append(
                f"[master-skill/test-run-report.md] Execution table missing skills: {missing_skills}"
            )

    # Confirm finding-deletion impact analysis is present and mentions all 9 skills.
    sec4_match = re.search(
        r"##\s*4\.\s*Finding-Deletion(.*?)(?=^##\s|\Z)",
        text,
        re.DOTALL | re.MULTILINE,
    )
    if not sec4_match:
        errors.append(
            "[master-skill/test-run-report.md] Missing Section 4 Finding-Deletion Change-Propagation Test."
        )
    else:
        sec4 = sec4_match.group(1)
        missing_in_sec4 = [s for s in EXPECTED_SKILLS if s not in sec4]
        if missing_in_sec4:
            errors.append(
                "[master-skill/test-run-report.md] Finding-deletion matrix missing skills: "
                f"{missing_in_sec4}"
            )
        if not re.search(r"RE-RUN|UNCHANGED", sec4):
            errors.append(
                "[master-skill/test-run-report.md] Finding-deletion analysis missing RE-RUN/UNCHANGED markers."
            )


def run_validate_repo(errors: list[str]) -> None:
    scripts_dir = ROOT / "scripts"
    sys.path.insert(0, str(scripts_dir))
    try:
        import validate_repo  # type: ignore
    except Exception as exc:
        errors.append(f"Failed to import scripts/validate_repo.py: {exc}")
        return
    code = validate_repo.validate_repo()
    if code != 0:
        errors.append(f"scripts/validate_repo.py failed with exit code {code}.")


def main() -> int:
    errors: list[str] = []

    print("=== Step 1: Validate existing standalone skills (validate_repo.py) ===")
    run_validate_repo(errors)

    print("\n=== Step 2: Validate required master-skill/ and skills/ files ===")
    files_to_zip: list[Path] = []
    for name in REQUIRED_MASTER_FILES:
        p = MASTER_DIR / name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty file: master-skill/{name}")
        else:
            files_to_zip.append(p)

    for skill_name in EXPECTED_SKILLS:
        p = SKILLS_DIR / skill_name / "SKILL.md"
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty file: skills/{skill_name}/SKILL.md")
        else:
            files_to_zip.append(p)

    print("\n=== Step 3: Validate relative links, secrets, placeholders & report structure ===")
    total_links = 0
    for name in REQUIRED_MASTER_FILES:
        p = MASTER_DIR / name
        if p.is_file() and p.suffix.lower() == ".md":
            total_links += check_links(p, errors)
            check_secrets_and_placeholders(p, errors)

    report_path = MASTER_DIR / "test-run-report.md"
    if report_path.is_file():
        check_test_run_report(report_path, errors)

    # Scan this packager script itself for accidental secrets (skip its regex pattern literal).
    check_secrets_and_placeholders(Path(__file__), errors, check_placeholders=False)

    if errors:
        print(f"\nBUILD FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Link check passed: {total_links} relative link(s) verified inside master-skill/*.md.")
    print("Secret & placeholder scan passed (0 issues).")
    print("Report structure check passed (9-row execution table + 9-skill deletion matrix).")

    print("\n=== Step 4: Build Moodle ZIP archive ===")
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUTPUT_ZIP, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in files_to_zip:
            arcname = file_path.relative_to(ROOT).as_posix()
            zf.write(file_path, arcname=arcname)

    # Verify archive integrity and print exact entries + sizes.
    with zipfile.ZipFile(OUTPUT_ZIP, mode="r") as zf:
        bad_member = zf.testzip()
        if bad_member is not None:
            print(f"BUILD FAILED: Corrupted ZIP entry '{bad_member}'.")
            return 1
        infos = zf.infolist()
        print(f"\nCreated: {OUTPUT_ZIP.relative_to(ROOT).as_posix()} ({OUTPUT_ZIP.stat().st_size:,} bytes compressed)")
        print(f"Entries ({len(infos)} files):")
        total_uncompressed = 0
        for info in infos:
            total_uncompressed += info.file_size
            print(f"  - {info.filename:<42} {info.file_size:>8,} bytes  (deflated {info.compress_size:>7,} bytes)")
        print(f"Total uncompressed size: {total_uncompressed:,} bytes")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
