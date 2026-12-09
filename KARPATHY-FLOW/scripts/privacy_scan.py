"""Read-only privacy and credential scanner; never prints secret values."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from brain_common import default_vault, iter_files, rel_posix

PATTERNS = [
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("openai-style-key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("credential-assignment", re.compile(r"(?i)\b(?:api[_-]?key|access[_-]?token|auth[_-]?token|password|secret)\b\s*[:=]\s*[\"']?[A-Za-z0-9_./+=:-]{20,}")),
]


def scan(root: Path) -> dict:
    findings: list[dict] = []
    scanned = 0
    for path in iter_files(root, {".md", ".markdown", ".txt", ".json", ".yaml", ".yml", ".toml", ".env", ".py", ".js", ".ts", ".sh"}, include_obsidian=True):
        try:
            if path.stat().st_size > 2_000_000:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        scanned += 1
        rel = rel_posix(path, root)
        for line_no, line in enumerate(text.splitlines(), 1):
            for kind, pattern in PATTERNS:
                if pattern.search(line):
                    findings.append({"severity": "critical" if kind in {"private-key", "openai-style-key", "github-token", "slack-token", "aws-access-key"} else "review", "kind": kind, "file": rel, "line": line_no})
    remote = ""
    try:
        result = subprocess.run(["git", "-C", str(root), "remote", "-v"], capture_output=True, text=True, timeout=10)
        remote = result.stdout.strip().splitlines()[0] if result.stdout.strip() else ""
    except (OSError, subprocess.SubprocessError):
        pass
    return {"vault": str(root), "files_scanned": scanned, "findings": findings, "finding_count": len(findings), "git_remote": remote}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--stdout", action="store_true")
    args = parser.parse_args()
    root = (args.vault or default_vault()).expanduser().resolve()
    result = scan(root)
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.stdout:
        print(text, end="")
    elif args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
        print(json.dumps({"written": str(args.output), "finding_count": result["finding_count"]}, indent=2))
    else:
        print(text, end="")
    return 1 if result["finding_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
