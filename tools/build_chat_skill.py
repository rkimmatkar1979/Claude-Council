#!/usr/bin/env python3
"""Package the Claude chat edition of the skill as an uploadable ZIP.

Claude chat (claude.ai, desktop and mobile apps) expects a ZIP whose root
holds one folder named after the skill, containing SKILL.md and any extra
files. The description must be 200 characters or fewer.

Usage: python3 tools/build_chat_skill.py [OUTPUT_ZIP]
Default output: dist/consulting-council-chat.zip
"""

from __future__ import annotations

import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_NAME = "consulting-council"
INCLUDE = [
    ("chat/SKILL.md", "SKILL.md"),
    ("LICENSE", "LICENSE"),
    ("references", "references"),
    ("scripts/calc.py", "scripts/calc.py"),
    ("scripts/guardrails.py", "scripts/guardrails.py"),
    ("assets/templates", "assets/templates"),
]
MAX_NAME, MAX_DESCRIPTION = 64, 200


def frontmatter(path: str) -> dict[str, str]:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise SystemExit(f"{path}: missing YAML frontmatter")
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def check(skill_md: str) -> dict[str, str]:
    fields = frontmatter(skill_md)
    name, description = fields.get("name", ""), fields.get("description", "")
    if name != SKILL_NAME:
        raise SystemExit(f"name must be '{SKILL_NAME}', got '{name}'")
    if len(name) > MAX_NAME:
        raise SystemExit(f"name is {len(name)} characters; max {MAX_NAME}")
    if not description or len(description) > MAX_DESCRIPTION:
        raise SystemExit(f"description is {len(description)} characters; must be 1-{MAX_DESCRIPTION}")
    return fields


def build(output: str) -> list[str]:
    check(os.path.join(ROOT, "chat", "SKILL.md"))
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    written = []
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as zf:
        for src, dest in INCLUDE:
            src_path = os.path.join(ROOT, src)
            if os.path.isdir(src_path):
                for folder, _dirs, files in sorted(os.walk(src_path)):
                    for name in sorted(files):
                        if name.endswith((".pyc", ".DS_Store")):
                            continue
                        full = os.path.join(folder, name)
                        rel = os.path.relpath(full, src_path)
                        arc = f"{SKILL_NAME}/{dest}/{rel}".replace(os.sep, "/")
                        zf.write(full, arc)
                        written.append(arc)
            else:
                arc = f"{SKILL_NAME}/{dest}"
                zf.write(src_path, arc)
                written.append(arc)
    return written


def main(argv: list[str]) -> int:
    output = argv[0] if argv else os.path.join(ROOT, "dist", "consulting-council-chat.zip")
    files = build(output)
    print(f"Built {output} with {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
