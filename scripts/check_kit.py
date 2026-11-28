"""Check that the agency kit is consistent. Run: python scripts/check_kit.py [ROOT]

Checks:
- every agent in .claude/agents has front matter with name (matching the file name) and description;
- every agent has a memory file in agency/memory/, and every memory file has an agent;
- every agent and skill points at its own memory file and the required sections exist;
- every agent named in CLAUDE.md exists, and every agent is listed in CLAUDE.md;
- every skill has front matter with name (matching its folder) and description;
- every repo path written in backticks (agency/..., .claude/...) exists;
- no absolute user paths and nothing that looks like a secret.
Exit code 0 when all checks pass, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

MEMORY_SECTIONS = ("## Lessons", "## User preferences", "## Mistakes not to repeat")
SECRET_PATTERNS = [
    re.compile(r"\b(sk|pk|rk)_(live|test)_[A-Za-z0-9]{10,}"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]
USER_PATH = re.compile(r"[A-Za-z]:\\Users\\|/Users/[^/\s]+/|/home/[^/\s]+/")
BACKTICK_PATH = re.compile(r"`((?:agency|\.claude|scripts|examples)/[^`\s]*)`")


def front_matter(text: str) -> dict[str, str] | None:
    match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


def path_exists(root: Path, raw: str) -> bool:
    """A backticked path exists, ignoring placeholders like <client> and YYYY-MM-DD."""
    if "<" in raw or "YYYY" in raw or "*" in raw:
        prefix = re.split(r"<|YYYY|\*", raw)[0].rstrip("/")
        return not prefix or (root / prefix).exists()
    return (root / raw.rstrip("/")).exists()


def check(root: Path) -> list[str]:
    errors: list[str] = []
    agents_dir = root / ".claude" / "agents"
    memory_dir = root / "agency" / "memory"
    agents = sorted(p.stem for p in agents_dir.glob("*.md"))
    if not agents:
        return [f"no agents found in {agents_dir}"]

    for name in agents:
        path = agents_dir / f"{name}.md"
        text = path.read_text(encoding="utf-8")
        meta = front_matter(text)
        if meta is None:
            errors.append(f"{path.relative_to(root)}: missing front matter")
            continue
        if meta.get("name") != name:
            errors.append(f"{path.relative_to(root)}: name '{meta.get('name')}' does not match file name '{name}'")
        if len(meta.get("description", "")) < 20:
            errors.append(f"{path.relative_to(root)}: description missing or too short")
        if f"agency/memory/{name}.md" not in text:
            errors.append(f"{path.relative_to(root)}: does not tell the agent to read agency/memory/{name}.md")
        memory = memory_dir / f"{name}.md"
        if not memory.exists():
            errors.append(f"agency/memory/{name}.md: missing (agent '{name}' has no memory)")
        else:
            memory_text = memory.read_text(encoding="utf-8")
            for section in MEMORY_SECTIONS:
                if section not in memory_text:
                    errors.append(f"agency/memory/{name}.md: missing section '{section}'")

    for memory in memory_dir.glob("*.md"):
        if memory.stem != "README" and memory.stem not in agents:
            errors.append(f"agency/memory/{memory.name}: no agent with this name")

    director = root / "CLAUDE.md"
    if not director.exists():
        errors.append("CLAUDE.md: missing")
    else:
        director_text = director.read_text(encoding="utf-8")
        listed = set(re.findall(r"^\|\s*`([a-z0-9-]+)`\s*\|", director_text, re.M))
        for name in sorted(listed - set(agents)):
            errors.append(f"CLAUDE.md: lists agent '{name}' but .claude/agents/{name}.md does not exist")
        for name in sorted(set(agents) - listed):
            errors.append(f"CLAUDE.md: agent '{name}' is missing from the departments table")

    for skill in sorted((root / ".claude" / "skills").glob("*/SKILL.md")):
        meta = front_matter(skill.read_text(encoding="utf-8"))
        rel = skill.relative_to(root)
        if meta is None:
            errors.append(f"{rel}: missing front matter")
        elif meta.get("name") != skill.parent.name:
            errors.append(f"{rel}: name '{meta.get('name')}' does not match folder '{skill.parent.name}'")
        elif len(meta.get("description", "")) < 20:
            errors.append(f"{rel}: description missing or too short")

    for path in sorted(root.rglob("*.md")):
        if any(part in {".git", "node_modules"} for part in path.parts):
            continue
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        if rel.parts[:1] != ("examples",):
            for raw in BACKTICK_PATH.findall(text):
                if not path_exists(root, raw):
                    errors.append(f"{rel}: path `{raw}` does not exist")
        if USER_PATH.search(text):
            errors.append(f"{rel}: contains an absolute user path; use paths relative to the project")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"{rel}: contains something that looks like a secret")
    return errors


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    errors = check(root)
    for error in errors:
        print(f"FAIL {error}")
    if errors:
        print(f"{len(errors)} problem(s) found.")
        return 1
    print("Kit OK: agents, memory, skills and paths are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
