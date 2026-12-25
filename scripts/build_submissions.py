#!/usr/bin/env python3
"""Merge each skill's SKILL.md and test-example.md into submission.md."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def extract_skill_title(skill_md_text: str, fallback: str) -> str:
    """Extract the first Markdown H1 heading or YAML name field."""
    for line in skill_md_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    match = re.search(r"^name:\s*(.+)$", skill_md_text, re.MULTILINE)
    if match:
        return match.group(1).strip().strip("\"'")
    return fallback


def strip_frontmatter(text: str) -> str:
    """Keep YAML frontmatter inside a fenced block so Moodle Markdown renders cleanly."""
    if text.startswith("---\n"):
        parts = text.split("---\n", 2)
        if len(parts) == 3:
            yaml_block = parts[1].strip()
            body = parts[2].lstrip("\n")
            return f"```yaml\n{yaml_block}\n```\n\n{body}"
    return text


def build_submission(skill_dir: Path) -> Path:
    skill_md_path = skill_dir / "SKILL.md"
    test_md_path = skill_dir / "test-example.md"
    out_path = skill_dir / "submission.md"

    if not skill_md_path.is_file():
        raise FileNotFoundError(f"Missing SKILL.md in {skill_dir}")
    if not test_md_path.is_file():
        raise FileNotFoundError(f"Missing test-example.md in {skill_dir}")

    skill_raw = skill_md_path.read_text(encoding="utf-8").strip()
    test_raw = test_md_path.read_text(encoding="utf-8").strip()

    title = extract_skill_title(skill_raw, skill_dir.name)
    skill_display = strip_frontmatter(skill_raw)

    merged = (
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

    out_path.write_text(merged, encoding="utf-8", newline="\n")
    return out_path


def main() -> None:
    if not SKILLS_DIR.is_dir():
        raise SystemExit(f"Skills directory not found: {SKILLS_DIR}")

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        raise SystemExit(f"No skill directories found in {SKILLS_DIR}")

    for skill_dir in skill_dirs:
        out_path = build_submission(skill_dir)
        print(f"Generated: {out_path.relative_to(ROOT)}")

    print(f"Done. Built {len(skill_dirs)} submission file(s).")


if __name__ == "__main__":
    main()
