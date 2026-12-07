#!/usr/bin/env python3
"""Stage ProductAtlas Markdown into Zensical's required docs_dir.

The source knowledge base stays in its existing repository directories.
Only the generated .build/docs directory is used as the static-site input.
"""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / ".build"
DOCS_DIR = BUILD_DIR / "docs"

ROOT_DOCUMENTS = {
    "README.md": "index.md",
    "CATALOG.md": "CATALOG.md",
    "AGENTS.md": "AGENTS.md",
    "CONTRIBUTING.md": "CONTRIBUTING.md",
}

CONTENT_DIRECTORIES = (
    "products",
    "features",
    "observations",
    "patterns",
    "kits",
    "templates",
)


def ignore_generated_and_hidden(
    directory: str, names: list[str]
) -> set[str]:
    """Keep hidden files, caches, and OS metadata out of the published site."""
    ignored = {
        name
        for name in names
        if name.startswith(".")
        or name in {"__pycache__", "Thumbs.db", ".DS_Store"}
    }
    return ignored


def main() -> None:
    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)

    DOCS_DIR.mkdir(parents=True)

    for source_name, target_name in ROOT_DOCUMENTS.items():
        source = ROOT / source_name
        if not source.is_file():
            raise FileNotFoundError(f"Required ProductAtlas document is missing: {source}")
        shutil.copy2(source, DOCS_DIR / target_name)

    copied_directories: list[str] = []
    for directory_name in CONTENT_DIRECTORIES:
        source = ROOT / directory_name
        if not source.is_dir():
            continue

        shutil.copytree(
            source,
            DOCS_DIR / directory_name,
            ignore=ignore_generated_and_hidden,
        )
        copied_directories.append(directory_name)

    file_count = sum(1 for path in DOCS_DIR.rglob("*") if path.is_file())
    print(
        f"Prepared {file_count} documentation files in {DOCS_DIR.relative_to(ROOT)} "
        f"from: {', '.join(copied_directories)}"
    )


if __name__ == "__main__":
    main()
