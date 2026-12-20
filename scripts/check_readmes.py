#!/usr/bin/env python3
"""Validate the per-language READMEs and links in this repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NON_LANGUAGE_DIRS = {"scripts", "_website"}
REQUIRED_HEADINGS = (
    "## Hello, World!",
    "## What you can build",
    "## Good to know",
    "## Links",
)
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
ROW_RE = re.compile(
    r"^\|\s*\[[^\]]+\]\(([^)/]+)/README\.md\)\s*\|\s*\[`([^`]+)`\]\(([^)]+)\)\s*\|",
    re.MULTILINE,
)


def language_dirs() -> list[Path]:
    return sorted(
        p
        for p in ROOT.iterdir()
        if p.is_dir()
        and not p.name.startswith((".", "_"))
        and p.name not in NON_LANGUAGE_DIRS
    )


def relative_links(markdown: str) -> list[str]:
    return [
        target
        for target in LINK_RE.findall(markdown)
        if not target.startswith(("http://", "https://", "mailto:", "#"))
    ]


def check_relative_links(md_path: Path, markdown: str) -> list[str]:
    errors: list[str] = []
    for target in relative_links(markdown):
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        resolved = (md_path.parent / clean).resolve()
        try:
            resolved.relative_to(ROOT)
        except ValueError:
            errors.append(
                f"{md_path.relative_to(ROOT)}: link escapes the repository: {target}"
            )
            continue
        if not resolved.exists():
            errors.append(f"{md_path.relative_to(ROOT)}: broken link: {target}")
    return errors


def check_language_readme(lang_dir: Path) -> list[str]:
    errors: list[str] = []
    readme = lang_dir / "README.md"
    if not readme.is_file():
        return [f"{lang_dir.name}/: missing README.md"]

    text = readme.read_text(encoding="utf-8")
    lines = {line.strip() for line in text.splitlines()}
    for heading in REQUIRED_HEADINGS:
        if heading not in lines:
            errors.append(f"{readme.relative_to(ROOT)}: missing heading {heading!r}")
    for marker in ("**File:**", "**Run:**"):
        if marker not in text:
            errors.append(f"{readme.relative_to(ROOT)}: missing {marker}")
    errors.extend(check_relative_links(readme, text))

    # The README must link to at least one source file in its own folder.
    links_source = False
    for target in relative_links(text):
        clean = target.split("#", 1)[0]
        resolved = (lang_dir / clean).resolve()
        if (
            resolved.parent == lang_dir.resolve()
            and resolved.is_file()
            and resolved.name != "README.md"
        ):
            links_source = True
            break
    if not links_source:
        errors.append(f"{readme.relative_to(ROOT)}: does not link to its source file")
    return errors


def main() -> int:
    errors: list[str] = []
    dirs = language_dirs()

    for lang_dir in dirs:
        errors.extend(check_language_readme(lang_dir))

    root_readme = ROOT / "README.md"
    root_text = root_readme.read_text(encoding="utf-8")
    errors.extend(check_relative_links(root_readme, root_text))

    rows = {
        m.group(1): (m.group(2), m.group(3)) for m in ROW_RE.finditer(root_text)
    }
    for lang_dir in dirs:
        name = lang_dir.name
        if name not in rows:
            errors.append(f"README.md: no table row linking to {name}/README.md")
            continue
        label, path = rows[name]
        if not path.startswith(f"{name}/"):
            errors.append(
                f"README.md: row for {name} links outside its folder: {path}"
            )
        if not (ROOT / path).is_file():
            errors.append(f"README.md: row for {name} points to missing file: {path}")
        if label not in (path, Path(path).name):
            errors.append(
                f"README.md: row for {name} labels {label} but links {path}"
            )

    extra = sorted(set(rows) - {d.name for d in dirs})
    for name in extra:
        errors.append(f"README.md: table row for unknown folder: {name}")

    contributing = ROOT / "CONTRIBUTING.md"
    if contributing.is_file():
        errors.extend(
            check_relative_links(
                contributing, contributing.read_text(encoding="utf-8")
            )
        )

    if errors:
        print(f"Found {len(errors)} problem(s):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"OK: {len(dirs)} language folders checked "
        "(README headings, links, and root table)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
