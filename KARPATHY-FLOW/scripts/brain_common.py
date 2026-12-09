"""Shared, dependency-free helpers for the HermesVault second-brain tools."""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Iterable

EXCLUDED_DIRS = {".git", ".obsidian", "graphify-out", "__pycache__"}
GENERATED_RELS = {
    "KARPATHY-FLOW/INDEX.md",
    "KARPATHY-FLOW/HEALTH/vault-health.json",
    "KARPATHY-FLOW/HEALTH/privacy-scan.json",
    "KARPATHY-FLOW/GRAPH/graph.json",
    "KARPATHY-FLOW/GRAPH/GRAPH_REPORT.md",
    "KARPATHY-FLOW/GRAPH/GRAPH_REPORT.json",
}
WIKILINK_RE = re.compile(r"!?\[\[([^\]]+)\]\]")
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def default_vault() -> Path:
    configured = os.environ.get("OBSIDIAN_VAULT_PATH", "").strip()
    if configured:
        return Path(configured).expanduser().resolve()
    # scripts/ -> KARPATHY-FLOW/ -> vault/
    return Path(__file__).resolve().parents[2]


def rel_posix(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def is_excluded(rel: str, *, include_obsidian: bool = False) -> bool:
    parts = Path(rel).parts
    if not include_obsidian and ".obsidian" in parts:
        return True
    if any(part in EXCLUDED_DIRS for part in parts):
        return True
    if rel in GENERATED_RELS:
        return True
    if rel.startswith("KARPATHY-FLOW/HEALTH/") or rel.startswith("KARPATHY-FLOW/GRAPH/"):
        return True
    return False


def iter_files(root: Path, suffixes: Iterable[str] | None = None, *, include_obsidian: bool = False):
    """Yield files below root without descending into generated/vendor directories."""
    wanted = {s.lower() for s in suffixes} if suffixes else None
    root = root.resolve()
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = rel_posix(path, root)
        if is_excluded(rel, include_obsidian=include_obsidian):
            continue
        if wanted and path.suffix.lower() not in wanted:
            continue
        yield path


def iter_markdown(root: Path, *, include_obsidian: bool = False):
    return iter_files(root, {".md", ".markdown"}, include_obsidian=include_obsidian)


def parse_frontmatter(text: str) -> dict:
    """Parse the small YAML subset used by the vault without requiring PyYAML."""
    if not text.startswith("---"):
        return {}
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end = next((i for i in range(1, len(lines)) if lines[i].strip() in {"---", "..."}), None)
    if end is None:
        return {}
    result: dict[str, object] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            result[key] = [x.strip().strip("'\"") for x in value[1:-1].split(",") if x.strip()]
        else:
            result[key] = value.strip("'\"")
    return result


def title_from_text(text: str, fallback: str = "untitled") -> str:
    meta = parse_frontmatter(text)
    title = meta.get("title")
    if isinstance(title, str) and title.strip():
        return title.strip()
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return Path(fallback).stem


def page_title(path: Path, text: str | None = None) -> str:
    if text is None:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            text = ""
    return title_from_text(text, path.name)


def clean_wikilink(raw: str) -> str:
    target = raw.split("|", 1)[0].split("#", 1)[0].strip()
    if target.lower().endswith(".md"):
        target = target[:-3]
    return target.strip().strip("/")


def extract_wikilinks(text: str) -> list[str]:
    links: list[str] = []
    for match in WIKILINK_RE.finditer(text):
        target = clean_wikilink(match.group(1))
        if target and not re.match(r"^[a-z][a-z0-9+.-]*://", target, re.I):
            links.append(target)
    for match in MARKDOWN_LINK_RE.finditer(text):
        target = match.group(1).split("#", 1)[0].split("?", 1)[0].strip()
        if target and not re.match(r"^[a-z][a-z0-9+.-]*://", target, re.I) and not target.startswith("data:"):
            links.append(target)
    return links


def build_link_index(files: list[Path], root: Path) -> tuple[dict[str, str], dict[str, list[str]]]:
    """Return exact vault-relative and basename indexes for Obsidian links."""
    exact: dict[str, str] = {}
    by_name: dict[str, list[str]] = {}
    for path in files:
        rel = rel_posix(path, root)
        key = rel[:-3] if rel.lower().endswith(".md") else rel
        exact[key.casefold()] = rel
        by_name.setdefault(path.stem.casefold(), []).append(rel)
    return exact, by_name


def resolve_link(target: str, source: Path, root: Path, exact: dict[str, str], by_name: dict[str, list[str]]) -> tuple[str | None, str]:
    """Resolve a link as exact, source-relative, root-relative, or unique basename."""
    clean = clean_wikilink(target)
    if not clean:
        return None, "empty"
    candidates = [clean]
    source_rel_dir = source.resolve().parent.relative_to(root.resolve()).as_posix()
    if source_rel_dir not in {"."}:
        candidates.append(f"{source_rel_dir}/{clean}")
    for candidate in candidates:
        normalized = candidate.replace("\\", "/").lstrip("./").casefold()
        if normalized in exact:
            return exact[normalized], "exact"
    matches = by_name.get(Path(clean).name.casefold(), [])
    if len(matches) == 1:
        return matches[0], "unique-name"
    if len(matches) > 1:
        return None, "ambiguous"
    return None, "missing"


def first_summary(text: str, limit: int = 180) -> str:
    in_fm = text.startswith("---")
    lines = text.splitlines()
    start = 0
    if in_fm:
        end = next((i for i in range(1, len(lines)) if lines[i].strip() in {"---", "..."}), None)
        start = end + 1 if end is not None else 0
    for line in lines[start:]:
        value = line.strip()
        if not value or value.startswith(("#", ">", "-", "*", "|", "```")):
            continue
        return value[:limit].rstrip()
    return ""
