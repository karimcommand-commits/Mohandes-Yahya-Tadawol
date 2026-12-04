#!/usr/bin/env python3
"""Build a deterministic inventory of Markdown knowledge in this repository."""

from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "docs" / "research" / "KNOWLEDGE-INDEX.md"
EXCLUDED_PARTS = {
    ".git", ".venv", "venv", "__pycache__", "node_modules",
    ".pytest_cache", ".mypy_cache", "data", "dist", "build",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def headings(path: Path) -> list[str]:
    found: list[str] = []
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return found
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            found.append(stripped[:180])
    return found[:30]


def main() -> None:
    entries: list[tuple[str, str, list[str]]] = []
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT).as_posix()
        if relative == OUTPUT.relative_to(ROOT).as_posix():
            continue
        if any(part in EXCLUDED_PARTS for part in path.parts):
            continue
        entries.append((relative, digest(path), headings(path)))

    entries.sort(key=lambda item: item[0].casefold())
    lines = [
        "# فهرس المعرفة — مهندس يحيى للتداول",
        "",
        "> يُولّد هذا الملف آلياً من ملفات Markdown الموجودة في المستودع. "
        "هو فهرس بنيوي للمسارات والعناوين وبصمات المحتوى، وليس حكماً على صحة "
        "المعلومات أو صلاحيتها التداولية.",
        "",
        f"- عدد الملفات المفهرسة: **{len(entries)}**",
        "- آلية التحديث: GitHub Actions عند تغيّر ملفات المعرفة، ومرة يومياً.",
        "- مصدر الحقيقة: الملفات الأصلية؛ هذا الفهرس لا يستبدلها.",
        "",
        "## الملفات",
        "",
    ]
    for relative, sha, titles in entries:
        lines.append(f"### [{relative}](../../{relative})")
        lines.append("")
        lines.append(f"- SHA-256: {sha}")
        if titles:
            lines.append("- العناوين:")
            lines.extend(f"  - {title}" for title in titles)
        else:
            lines.append("- لا توجد عناوين Markdown واضحة.")
        lines.append("")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\\n".join(lines).rstrip() + "\\n", encoding="utf-8")


if __name__ == "__main__":
    main()
