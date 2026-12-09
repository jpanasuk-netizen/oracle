"""Search the live vault and return cited, read-only excerpts."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from brain_common import default_vault, first_summary, iter_markdown, page_title, parse_frontmatter, rel_posix


def search(root: Path, terms: list[str], limit: int) -> list[dict]:
    needles = [t.casefold() for t in terms if t.strip()]
    results: list[dict] = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8", errors="replace")
        hay = text.casefold()
        positions = [hay.find(n) for n in needles if hay.find(n) >= 0]
        if not positions:
            continue
        pos = min(positions)
        start = max(0, pos - 100)
        end = min(len(text), pos + 360)
        excerpt = re.sub(r"\s+", " ", text[start:end]).strip()
        meta = parse_frontmatter(text)
        results.append({"path": rel_posix(path, root), "title": page_title(path, text), "type": str(meta.get("type", "untyped")), "excerpt": excerpt})
    results.sort(key=lambda r: r["path"].casefold())
    return results[:limit]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--vault", type=Path, default=None)
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    root = (args.vault or default_vault()).expanduser().resolve()
    print(json.dumps({"query": args.terms, "results": search(root, args.terms, args.limit)}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
