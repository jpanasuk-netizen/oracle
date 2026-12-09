#!/usr/bin/env python3
"""lint-corrections.py — make CORRECTIONS two-way.

CORRECTIONS.md says what is now false. If the note it corrects does not point
back, the note still reads as current (museum L55 / L71). This finds every
vault file named in CORRECTIONS.md and gives it a footer pointing at the
kill-list — once. Dry run by default.

Run:  py -3 10-Fleet/vault-loop/lint-corrections.py [--apply]
"""
import os
import re
import sys

VAULT = r"C:\Users\jpana\Documents\HermesVault"
CORRECTIONS = os.path.join(VAULT, "00-Shared", "BRAIN", "CORRECTIONS.md")
MARK = "> **Corrected:** this file is named in `00-Shared/BRAIN/CORRECTIONS.md`"
FOOTER = ("\n\n---\n" + MARK + ". Read it before repeating any number or claim from this file.\n")
APPLY = "--apply" in sys.argv

text = open(CORRECTIONS, encoding="utf-8").read()
# Backticked file-ish tokens, plus bare uppercase *.md names.
tokens = set(re.findall(r"`([^`\n]+\.(?:md|jsonl|xlsx|html))`", text))
tokens |= set(re.findall(r"\b([A-Z][A-Z0-9_-]{2,}\.md)\b", text))

# Index vault markdown by basename for resolution.
by_name = {}
for root, dirs, files in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in (".git", "agency-agents", "OpenMontage", "node_modules")]
    for f in files:
        if f.endswith(".md"):
            by_name.setdefault(f.lower(), []).append(os.path.join(root, f))

resolved, missing, already = [], [], []
for tok in sorted(tokens):
    base = os.path.basename(tok.replace("\\", "/"))
    if base.lower() == "corrections.md" or not base.lower().endswith(".md"):
        continue
    direct = os.path.join(VAULT, tok.replace("\\", "/"))
    hits = [direct] if os.path.isfile(direct) else by_name.get(base.lower(), [])
    # The law layer and the reference copies are not "notes with a corrected claim".
    skip = ("/00-Shared/BRAIN/", "/10-Fleet/agency-analogs/", "/10-Fleet/vault-loop/", "/00-Inbox/")
    hits = [h for h in hits if not any(s in h.replace("\\", "/") for s in skip)]
    hits = [h for h in hits if os.path.abspath(h) != os.path.join(VAULT, "INDEX.md")]
    if not hits:
        missing.append(tok)
        continue
    for h in hits:
        try:
            body = open(h, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if MARK in body:
            already.append(h)
        else:
            resolved.append(h)

print(f"targets named in CORRECTIONS: {len(tokens)}")
print(f"  notes to stamp : {len(resolved)}")
print(f"  already stamped: {len(set(already))}")
print(f"  named but not found in the vault: {len(missing)} -> {', '.join(missing[:8])}")
for p in resolved[:10]:
    print("   +", os.path.relpath(p, VAULT))

if APPLY:
    changed = 0
    for p in sorted(set(resolved)):
        body = open(p, encoding="utf-8", errors="replace").read()
        if MARK in body:
            continue
        with open(p, "a", encoding="utf-8") as f:
            f.write(FOOTER)
        changed += 1
    print(f"stamped {changed} file(s)")
else:
    print("dry run — pass --apply to stamp")
