#!/usr/bin/env python3
"""Validate the public repository layout and catch common privacy mistakes."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("tldraw-create", "tldraw-recreate")
ROOT_REQUIRED = (
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "SECURITY.md",
    ".gitignore",
    "scripts/validate_skill.py",
)
SKILL_REQUIRED = {
    "tldraw-create": (
        "SKILL.md",
        "agents/openai.yaml",
        "references/creation-gates.md",
        "references/concept-fidelity-loop.md",
        "references/semantic-module-plan.md",
        "scripts/tldraw_api.py",
    ),
    "tldraw-recreate": (
        "SKILL.md",
        "agents/openai.yaml",
        "references/quality-gates.md",
        "scripts/tldraw_api.py",
    ),
}
PRIVATE_PATTERNS = {
    "macOS user path": re.compile("/" + r"Users/[^/\s]+/"),
    "Windows user path": re.compile(r"[A-Za-z]:\\" + r"Users\\[^\\\s]+\\"),
    "WeChat account id": re.compile(r"\bwx" + r"id_[A-Za-z0-9_-]+", re.IGNORECASE),
    "WeChat container path": re.compile(
        r"com\.ten" + r"cent\.(?:xin)?wechat", re.IGNORECASE
    ),
    "temporary WeChat export": re.compile(r"\bRW" + r"Temp\b", re.IGNORECASE),
    "tldraw live working directory": re.compile(
        r"Application Support/tldraw/" + r"working/", re.IGNORECASE
    ),
}
TEXT_SUFFIXES = {
    "",
    ".md",
    ".py",
    ".yaml",
    ".yml",
    ".txt",
    ".json",
    ".toml",
    ".sh",
    ".gitignore",
}
FORBIDDEN_SKILL_SUFFIXES = {
    ".tldraw",
    ".sqlite",
    ".db",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".mp4",
    ".mov",
}
MAX_GENERAL_FILE_BYTES = 5 * 1024 * 1024
MAX_EXAMPLE_FILE_BYTES = 25 * 1024 * 1024


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        raise ValueError("missing or malformed YAML frontmatter")

    values: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in match.group(1).splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        key_match = re.match(r"^([a-zA-Z0-9_-]+):(?:\s*(.*))?$", raw_line)
        if key_match:
            current_key = key_match.group(1)
            value = (key_match.group(2) or "").strip()
            if value not in {">", ">-", "|", "|-"}:
                values[current_key] = value.strip('"\'')
            else:
                values[current_key] = ""
        elif current_key and raw_line.startswith((" ", "\t")):
            values[current_key] = (values[current_key] + " " + raw_line.strip()).strip()
        else:
            raise ValueError(f"unsupported frontmatter line: {raw_line!r}")
    return values


def iter_repository_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.relative_to(ROOT).parts
    )


def main() -> int:
    errors: list[str] = []

    for relative in ROOT_REQUIRED:
        if not (ROOT / relative).is_file():
            errors.append(f"missing root file: {relative}")

    for skill_name in SKILLS:
        skill_dir = ROOT / "skills" / skill_name
        for relative in SKILL_REQUIRED[skill_name]:
            if not (skill_dir / relative).is_file():
                errors.append(f"missing {skill_name} file: {relative}")

        skill_md = skill_dir / "SKILL.md"
        if skill_md.is_file():
            try:
                metadata = parse_frontmatter(skill_md)
            except (OSError, UnicodeDecodeError, ValueError) as exc:
                errors.append(f"{skill_name}/SKILL.md: {exc}")
            else:
                if metadata.get("name") != skill_name:
                    errors.append(
                        f"{skill_name}/SKILL.md name is {metadata.get('name')!r}"
                    )
                if not metadata.get("description"):
                    errors.append(f"{skill_name}/SKILL.md has no description")
                unexpected = set(metadata) - {"name", "description"}
                if unexpected:
                    errors.append(
                        f"{skill_name}/SKILL.md has unexpected keys: "
                        + ", ".join(sorted(unexpected))
                    )

        for path in skill_dir.rglob("*"):
            if path.is_symlink():
                errors.append(f"skill contains symlink: {path.relative_to(ROOT)}")
            if path.is_file() and path.suffix.lower() in FORBIDDEN_SKILL_SUFFIXES:
                errors.append(f"skill contains project/media file: {path.relative_to(ROOT)}")

    for path in iter_repository_files():
        relative = path.relative_to(ROOT)
        limit = (
            MAX_EXAMPLE_FILE_BYTES
            if relative.parts and relative.parts[0] == "examples"
            else MAX_GENERAL_FILE_BYTES
        )
        if path.stat().st_size > limit:
            errors.append(
                f"file too large ({path.stat().st_size} bytes): {relative}"
            )

        if path.suffix.lower() not in TEXT_SUFFIXES and path.name != ".gitignore":
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in PRIVATE_PATTERNS.items():
            if pattern.search(content):
                errors.append(f"{label} found in {relative}")

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Repository valid: {len(SKILLS)} skills, {len(iter_repository_files())} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
