#!/usr/bin/env python3
"""Lightweight ProductAtlas front-matter and ID validation."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".github"}
seen = {}
errors = []

for path in ROOT.rglob("*.md"):
    if any(part in SKIP for part in path.parts):
        continue
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not match:
        continue
    id_match = re.search(r"^id:\s*([^\s#]+)\s*$", match.group(1), re.M)
    if not id_match:
        continue
    record_id = id_match.group(1).strip("'\"")
    if record_id in seen:
        errors.append(f"duplicate id {record_id}: {seen[record_id]} and {path.relative_to(ROOT)}")
    else:
        seen[record_id] = path.relative_to(ROOT)

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"ProductAtlas validation passed: {len(seen)} unique IDs.")
