#!/usr/bin/env python3
"""Validate deliverables/author-submission/ and build dist/author-submission.zip (stdlib only)."""

import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DELIVERABLE_DIR = ROOT / "deliverables" / "author-submission"
DIST_DIR = ROOT / "dist"
OUTPUT_ZIP = DIST_DIR / "author-submission.zip"

DELIVERABLE_FILES = [
    "deliverables/author-submission/author-deliverable.md",
    "deliverables/author-submission/evidence-brief.md",
    "deliverables/author-submission/EXECUTION_GUIDE.md",
]

PACKAGE_FILES = DELIVERABLE_FILES + [
    "skills/01-title/SKILL.md",
    "skills/02-keywords/SKILL.md",
    "skills/03-abstract/SKILL.md",
]

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SECRET_PATTERNS = [
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{1,}"), "API key prefix 'sk-'"),
    (re.compile(r"\bghp_[A-Za-z0-9]{1,}"), "GitHub token prefix 'ghp_'"),
    (re.compile(r"\bAIza[0-9A-Za-z_\-]{1,}"), "Google API key prefix 'AIza'"),
    (re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"), "Private key header"),
]
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD)\b")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


def strip_markdown_code(text):
    """Remove fenced code blocks and inline code spans before scanning links."""
    out_lines = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if not in_fence:
            out_lines.append(INLINE_CODE_RE.sub("", line))
    return "\n".join(out_lines)


def normalize_lexical_relative(base_dir, target, root):
    """Resolve '.'/'..' lexically without Windows filesystem case-folding."""
    rel_base = base_dir.resolve().relative_to(root)
    parts = list(rel_base.parts)
    for seg in target.replace("\\", "/").split("/"):
        if seg in ("", "."):
            continue
        if seg == "..":
            if not parts:
                return None
            parts.pop()
        else:
            parts.append(seg)
    return pathlib.Path(*parts) if parts else pathlib.Path(".")


def path_exists_exact_case(root, rel_path):
    """Verify exact case-sensitive path segments (prevents Windows false passes)."""
    current = root
    for part in rel_path.parts:
        if not current.is_dir():
            return False
        entries = {entry.name for entry in current.iterdir()}
        if part not in entries:
            return False
        current = current / part
    return current.is_file()


def check_required_files(errors):
    files_to_zip = []
    for rel in PACKAGE_FILES:
        path = ROOT / rel
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"Missing or empty required file: {rel}")
        else:
            files_to_zip.append((rel, path))
    return files_to_zip


def check_links(errors, allowed_arcnames):
    root_resolved = ROOT.resolve()
    total_links = 0
    for rel in DELIVERABLE_FILES:
        md_path = ROOT / rel
        if not md_path.is_file():
            continue
        text = strip_markdown_code(md_path.read_text(encoding="utf-8"))
        for match in MD_LINK_RE.finditer(text):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith("#"):
                continue
            if re.match(r"^(?:https?|mailto|ftp):", raw_target, re.IGNORECASE):
                continue
            if re.match(r"^(?:file|javascript|data):", raw_target, re.IGNORECASE):
                errors.append(f"[{rel}] Forbidden URI scheme in link: '{raw_target}'")
                continue
            target = raw_target.split()[0].strip("<>").split("#", 1)[0]
            if not target:
                continue
            total_links += 1
            resolved = (md_path.parent / target).resolve()
            try:
                resolved.relative_to(root_resolved)
            except ValueError:
                errors.append(f"[{rel}] Relative link escapes repository root: '{raw_target}'")
                continue
            lexical_rel = normalize_lexical_relative(md_path.parent, target, root_resolved)
            if lexical_rel is None:
                errors.append(f"[{rel}] Relative link escapes repository root: '{raw_target}'")
                continue
            if not resolved.exists() or not resolved.is_file():
                errors.append(f"[{rel}] Broken relative link: '{raw_target}'")
                continue
            if not path_exists_exact_case(root_resolved, lexical_rel):
                errors.append(f"[{rel}] Case-mismatched relative link: '{raw_target}'")
                continue
            arc_target = lexical_rel.as_posix()
            if arc_target not in allowed_arcnames:
                errors.append(
                    f"[{rel}] Link target not included in ZIP package: '{raw_target}' -> '{arc_target}'"
                )
    return total_links


def check_counts_and_discrepancies(errors):
    deliverable_path = ROOT / "deliverables/author-submission/author-deliverable.md"
    if not deliverable_path.is_file():
        return {}
    text = deliverable_path.read_text(encoding="utf-8")
    counts = {}

    title_match = re.search(r"^### Final Title\s*\n+\*\*(.+?)\*\*\s*$", text, re.MULTILINE)
    if not title_match:
        errors.append("Could not extract Final Title under '### Final Title'.")
    else:
        title = title_match.group(1).strip()
        ws_words = len(title.split())
        hy_tokens = len([tok for tok in re.split(r"[\s-]+", title) if tok])
        counts["title_ws"] = ws_words
        counts["title_hy"] = hy_tokens
        counts["title"] = title
        if not (1 <= ws_words <= 16):
            errors.append(f"Final Title whitespace word count out of range (1..16): {ws_words}")
        if hy_tokens > 16:
            errors.append(f"Final Title hyphen-split token count exceeds 16: {hy_tokens}")
        if title.strip().lower() == "adaptive llm routing under budget constraints":
            errors.append(
                "Final Title duplicates the published paper's exact title verbatim."
            )

    abstract_match = re.search(
        r"^### Final Abstract\s*\n+(.+?)(?=\n\n- |\n### |\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    if not abstract_match:
        errors.append("Could not extract Final Abstract under '### Final Abstract'.")
    else:
        abstract = " ".join(abstract_match.group(1).strip().split())
        abs_words = len(abstract.split())
        counts["abstract_ws"] = abs_words
        if not (50 <= abs_words <= 150):
            errors.append(f"Final Abstract word count out of range (50..150): {abs_words}")
        if "10x and 38x" in abstract.lower():
            errors.append(
                "Final Abstract repeats the swapped '10x and 38x' latency prose discrepancy."
            )

    kw_match = re.search(
        r"^### Final Keywords[^\n]*\n+([^\n]+)",
        text,
        re.MULTILINE,
    )
    if not kw_match:
        errors.append("Could not extract comma-separated keywords under '### Final Keywords'.")
    else:
        raw_kw = kw_match.group(1).strip()
        keywords = [item.strip() for item in raw_kw.split(",") if item.strip()]
        counts["keywords_count"] = len(keywords)
        counts["keywords"] = keywords
        if not (5 <= len(keywords) <= 7):
            errors.append(f"Final Keywords count out of range (5..7): {len(keywords)}")

    return counts


def check_hygiene(errors):
    for rel in DELIVERABLE_FILES:
        path = ROOT / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for match in EMAIL_RE.finditer(text):
            errors.append(f"[{rel}] Email address detected: '{match.group(0)}'")
        for pattern, desc in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                errors.append(f"[{rel}] Potential secret ({desc}) detected: '{match.group(0)}'")
        for lineno, line in enumerate(text.splitlines(), start=1):
            if PLACEHOLDER_RE.search(line):
                errors.append(f"[{rel}:{lineno}] Placeholder token detected: {line.strip()[:80]}")


def main():
    errors = []

    print("=== Step 1: Check 6 required package files ===")
    files_to_zip = check_required_files(errors)
    if len(files_to_zip) == len(PACKAGE_FILES):
        print(f"PASS: All {len(PACKAGE_FILES)} required files exist and are non-empty.")

    print("\n=== Step 2: Check relative Markdown link integrity (on disk + in ZIP) ===")
    allowed_arcnames = set(PACKAGE_FILES)
    total_links = check_links(errors, allowed_arcnames)
    if not any("link" in err.lower() for err in errors):
        print(
            f"PASS: {total_links} relative link(s) across 3 deliverable Markdown files "
            "resolve case-exactly on disk and inside the 6 ZIP entries."
        )

    print("\n=== Step 3: Check Final Title, Abstract & Keyword counts + discrepancy guards ===")
    counts = check_counts_and_discrepancies(errors)
    if "title_ws" in counts:
        print(
            f"  Title:    {counts['title_ws']} whitespace words, "
            f"{counts['title_hy']} hyphen-split tokens (limit: <= 16)"
        )
    if "abstract_ws" in counts:
        print(
            f"  Abstract: {counts['abstract_ws']} whitespace words (limit: 50-150)"
        )
    if "keywords_count" in counts:
        print(
            f"  Keywords: {counts['keywords_count']} terms (target: 5-7) -> "
            f"{', '.join(counts['keywords'])}"
        )

    print("\n=== Step 4: Privacy, secret & placeholder hygiene scan ===")
    hygiene_before = len(errors)
    check_hygiene(errors)
    if len(errors) == hygiene_before:
        print("PASS: 0 email addresses, 0 API key/token patterns, 0 TODO/TBD placeholders.")

    if errors:
        print(f"\nBUILD FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("\n=== Step 5: Build dist/author-submission.zip ===")
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUTPUT_ZIP, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for arcname, file_path in files_to_zip:
            zf.write(file_path, arcname=arcname)

    with zipfile.ZipFile(OUTPUT_ZIP, mode="r") as zf:
        bad_member = zf.testzip()
        if bad_member is not None:
            print(f"BUILD FAILED: Corrupted ZIP member '{bad_member}'.")
            return 1
        infos = zf.infolist()
        if [info.filename for info in infos] != PACKAGE_FILES:
            print("BUILD FAILED: ZIP entries do not match the 6 expected repo-relative paths.")
            return 1
        print(
            f"PASS: Created {OUTPUT_ZIP.relative_to(ROOT).as_posix()} "
            f"({OUTPUT_ZIP.stat().st_size:,} bytes compressed)"
        )
        print(f"Entries ({len(infos)} files):")
        total_uncompressed = 0
        for info in infos:
            total_uncompressed += info.file_size
            print(
                f"  - {info.filename:<54} {info.file_size:>8,} bytes  "
                f"(deflated {info.compress_size:>7,} bytes)"
            )
        print(f"Total uncompressed size: {total_uncompressed:,} bytes")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
