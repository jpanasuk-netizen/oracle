"""Read-only health check for the live HermesVault."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from brain_common import (
    build_link_index,
    default_vault,
    extract_wikilinks,
    iter_markdown,
    parse_frontmatter,
    rel_posix,
    resolve_link,
)

REQUIRED = [
    "00-Shared/BRAIN/BRAIN.md",
    "00-Shared/BRAIN/bots/hermes-bot.md",
    "KARPATHY-FLOW/FLOW_SPEC.md",
    "KARPATHY-FLOW/raw",
    "KARPATHY-FLOW/wiki",
    "KARPATHY-FLOW/ctx",
    "KARPATHY-FLOW/mem",
    "KARPATHY-FLOW/output",
    "KARPATHY-FLOW/identity",
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=None)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--fail-on-errors", action="store_true")
    args = parser.parse_args()
    root = (args.vault or default_vault()).expanduser().resolve()
    if not root.is_dir():
        payload = {"ok": False, "error": f"vault not found: {root}"}
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(json.dumps(payload) if args.json else f"Vault not found: {root}")
        return 2

    files = list(iter_markdown(root))
    texts: dict[Path, str] = {}
    for path in files:
        try:
            texts[path] = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            texts[path] = ""
    exact, by_name = build_link_index(files, root)
    link_counts: Counter[str] = Counter()
    broken: list[dict[str, str]] = []
    for path, text in texts.items():
        for target in extract_wikilinks(text):
            resolved, status = resolve_link(target, path, root, exact, by_name)
            if resolved:
                link_counts[status] += 1
            else:
                link_counts[status] += 1
                if status in {"missing", "ambiguous"} and len(broken) < 100:
                    broken.append({"source": rel_posix(path, root), "target": target, "status": status})

    required_missing = [p for p in REQUIRED if not (root / p).exists()]
    types = Counter(str(parse_frontmatter(text).get("type", "untyped")) for text in texts.values())
    result = {
        "ok": not required_missing,
        "vault": str(root),
        "markdown_files": len(files),
        "bytes": sum(path.stat().st_size for path in files),
        "required_missing": required_missing,
        "link_resolution": dict(sorted(link_counts.items())),
        "frontmatter_types": dict(sorted(types.items())),
        "broken_link_samples": broken,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Vault: {root}")
        print(f"Markdown: {len(files)} files, {result['bytes']:,} bytes")
        print(f"Required paths: {'OK' if not required_missing else 'MISSING ' + ', '.join(required_missing)}")
        print(f"Links: {dict(sorted(link_counts.items()))}")
        print(f"Unresolved samples: {len(broken)}")
    return 1 if args.fail_on_errors and required_missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
