#!/usr/bin/env python3
"""Portable frontmatter validator for one or more Codex skill folders."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ALLOWED_KEYS = {"name", "description"}
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(skill_md: Path) -> dict[str, str]:
    content = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---(?:\n|$)", content, re.DOTALL)
    if not match:
        raise ValueError("missing or malformed YAML frontmatter")

    values: dict[str, str] = {}
    current_key: str | None = None
    for line_number, raw_line in enumerate(match.group(1).splitlines(), start=2):
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue

        key_match = re.match(r"^([A-Za-z0-9_-]+):(?:\s*(.*))?$", raw_line)
        if key_match:
            key = key_match.group(1)
            if key in values:
                raise ValueError(f"duplicate frontmatter key {key!r} on line {line_number}")
            current_key = key
            value = (key_match.group(2) or "").strip()
            values[key] = "" if value in {">", ">-", "|", "|-"} else value.strip('"\'')
            continue

        if current_key and raw_line.startswith((" ", "\t")):
            values[current_key] = (values[current_key] + " " + raw_line.strip()).strip()
            continue

        raise ValueError(f"unsupported frontmatter syntax on line {line_number}")

    return values


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return ["SKILL.md not found"]

    try:
        metadata = parse_frontmatter(skill_md)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        return [str(exc)]

    unexpected = set(metadata) - ALLOWED_KEYS
    if unexpected:
        errors.append("unexpected frontmatter keys: " + ", ".join(sorted(unexpected)))

    name = metadata.get("name", "").strip()
    description = metadata.get("description", "").strip()

    if not name:
        errors.append("missing name")
    else:
        if len(name) > MAX_NAME_LENGTH:
            errors.append(f"name exceeds {MAX_NAME_LENGTH} characters")
        if not NAME_PATTERN.fullmatch(name):
            errors.append("name must use lowercase hyphen-case")
        if name != skill_dir.name:
            errors.append(f"name {name!r} does not match folder {skill_dir.name!r}")

    if not description:
        errors.append("missing description")
    else:
        if len(description) > MAX_DESCRIPTION_LENGTH:
            errors.append(f"description exceeds {MAX_DESCRIPTION_LENGTH} characters")
        if "<" in description or ">" in description:
            errors.append("description cannot contain angle brackets")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dirs", nargs="+", type=Path)
    args = parser.parse_args()

    failed = False
    for skill_dir in args.skill_dirs:
        errors = validate_skill(skill_dir.resolve())
        if errors:
            failed = True
            print(f"INVALID {skill_dir}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"VALID   {skill_dir}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
