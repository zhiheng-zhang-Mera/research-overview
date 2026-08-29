#!/usr/bin/env python3
"""Validate the public research-overview repository."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = [
    ROOT / "projects" / "01-primary-research.md",
    ROOT / "projects" / "02-secondary-project.md",
]
REQUIRED_FILES = [
    ROOT / "README.md",
    ROOT / "prompt.md",
    ROOT / "tasks.md",
    ROOT / ".gitignore",
    ROOT / "private" / "interview-cheatsheet.md",
    ROOT / "scripts" / "check_repo.py",
    *PROJECTS,
]
REQUIRED_DIRS = [ROOT / "projects", ROOT / "assets", ROOT / "private", ROOT / "scripts"]
PROJECT_HEADINGS = [
    "## Research Question / Problem",
    "## Why It Matters",
    "## My Contribution",
    "## Method / Architecture",
    "## Evidence / Current Results",
    "## Technical Stack",
    "## Technical Deep-Dive Anchors",
    "## Limitations",
    "## What I Would Extend Next",
    "## Links",
]
PRIVATE_REPOSITORY_URLS = [
    "github.com/zhiheng-zhang-mera/application-plan",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def internal_links(path: Path, text: str) -> list[tuple[str, Path]]:
    links: list[tuple[str, Path]] = []
    for match in re.finditer(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", text):
        raw = match.group(1).strip().split()[0].strip("<>")
        if raw.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_text = unquote(raw.split("#", 1)[0])
        if target_text:
            links.append((raw, (path.parent / target_text).resolve()))
    return links


def git_private_files() -> list[str] | None:
    probe = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "--is-inside-work-tree"],
        capture_output=True,
        text=True,
        check=False,
    )
    if probe.returncode != 0:
        return None
    tracked = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "private"],
        capture_output=True,
        text=True,
        check=False,
    )
    if tracked.returncode != 0:
        return ["<git ls-files failed>"]
    return [line for line in tracked.stdout.splitlines() if line.strip()]


def main() -> int:
    failures: list[str] = []
    notes: list[str] = []

    for path in REQUIRED_FILES:
        if not path.is_file():
            failures.append(f"missing required file: {path.relative_to(ROOT)}")
    for path in REQUIRED_DIRS:
        if not path.is_dir():
            failures.append(f"missing required directory: {path.relative_to(ROOT)}")

    if failures:
        print("RESEARCH OVERVIEW VALIDATION: FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    public_markdown = [ROOT / "README.md", *PROJECTS]
    placeholder_patterns = {
        "unfinished task marker": re.compile(r"\bTO" + r"DO\b", re.IGNORECASE),
        "replacement token": re.compile(r"REPLACE" + r"_WITH_[A-Z0-9_]+"),
        "confirmation placeholder": re.compile(r"\[CONFIRM(?:ATION)?\b", re.IGNORECASE),
    }
    for path in public_markdown:
        text = read_text(path)
        for label, pattern in placeholder_patterns.items():
            if pattern.search(text):
                failures.append(f"{label} found in {path.relative_to(ROOT)}")
        for raw, target in internal_links(path, text):
            try:
                target.relative_to(ROOT)
            except ValueError:
                failures.append(f"internal link escapes repository in {path.relative_to(ROOT)}: {raw}")
                continue
            if not target.exists():
                failures.append(f"unresolved internal link in {path.relative_to(ROOT)}: {raw}")
        lowered = text.lower()
        for private_url in PRIVATE_REPOSITORY_URLS:
            if private_url in lowered:
                failures.append(f"private repository linked from {path.relative_to(ROOT)}: {private_url}")

    readme = read_text(ROOT / "README.md")
    readme_lines = len(readme.splitlines())
    readme_words = len(re.findall(r"\b[\w'-]+\b", readme))
    if readme_lines > 180 or readme_words > 1300:
        failures.append(f"README is too long for screen sharing: {readme_lines} lines, {readme_words} words")
    selected_count = len(re.findall(r"^### \d+\. ", readme, flags=re.MULTILINE))
    if selected_count not in (2, 3):
        failures.append(f"README must feature 2 or 3 projects; found {selected_count}")

    for path in PROJECTS:
        text = read_text(path)
        for heading in PROJECT_HEADINGS:
            if heading not in text:
                failures.append(f"missing heading in {path.relative_to(ROOT)}: {heading}")

    ignore_text = read_text(ROOT / ".gitignore").splitlines()
    if "private/" not in {line.strip() for line in ignore_text}:
        failures.append(".gitignore does not ignore private/")

    tracked_private = git_private_files()
    if tracked_private is None:
        notes.append("git state unavailable; private tracking check skipped")
    elif tracked_private:
        failures.append("private files are tracked: " + ", ".join(tracked_private))

    if failures:
        print("RESEARCH OVERVIEW VALIDATION: FAIL")
        for failure in failures:
            print(f"- {failure}")
        for note in notes:
            print(f"NOTE: {note}")
        return 1

    print("RESEARCH OVERVIEW VALIDATION: PASS")
    print(f"- required files: {len(REQUIRED_FILES)}")
    print(f"- featured projects: {selected_count}")
    print(f"- README size: {readme_lines} lines, {readme_words} words")
    print("- project headings: complete")
    print("- public placeholders: none")
    print("- internal links: resolved")
    print("- private tracking: clear" if tracked_private == [] else "- private tracking: not checked")
    for note in notes:
        print(f"NOTE: {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
