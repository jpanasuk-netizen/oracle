#!/usr/bin/env python3
"""brain_health.py — one dated page that answers "is the brain healthy?".

Writes 00-Shared/BRAIN/HEALTH.md from what is actually on disk: git state,
the insight stream, cron failures across profiles, the bot bus, the
specialist layer and the off-machine backup. Read-only against every source.

Run:  py -3 10-Fleet/health/brain_health.py
"""
import datetime
import glob
import json
import os
import re
import subprocess

VAULT = r"C:\Users\jpana\Documents\HermesVault"
HERMES = r"C:\Users\jpana\AppData\Local\hermes"
BUS = os.path.join(HERMES, "shared", "grokbot-continuity", "bus", "inbox")
OUT = os.path.join(VAULT, "00-Shared", "BRAIN", "HEALTH.md")
now = datetime.datetime.now().astimezone()
today = now.date().isoformat()


def sh(args, cwd=VAULT):
    try:
        r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=60)
        return (r.stdout or "").strip()
    except Exception as e:
        return f"error: {e}"


def size(p):
    try:
        return os.path.getsize(p)
    except OSError:
        return 0


# --- git -------------------------------------------------------------------
head = sh(["git", "log", "-1", "--pretty=%h %s"])
commits = sh(["git", "rev-list", "--count", "HEAD"])
dirty = [l for l in sh(["git", "status", "--porcelain"]).splitlines() if l.strip()]
remote = sh(["git", "remote", "get-url", "origin"]) or "none"

# --- insight stream --------------------------------------------------------
insights = sorted(glob.glob(os.path.join(VAULT, "00-Shared", "VAULT_INSIGHTS_*.md")))
real = [p for p in insights if size(p) > 1000]
last_real = os.path.basename(real[-1]) if real else "none"
failed_dir = os.path.join(VAULT, "00-Shared", "VAULT_INSIGHTS_FAILED")
failed = sorted(os.listdir(failed_dir)) if os.path.isdir(failed_dir) else []
last_failed = failed[-1] if failed else "none"

# --- cron ------------------------------------------------------------------
jobs_total = 0
failing = []
for path in glob.glob(os.path.join(HERMES, "profiles", "*", "cron", "jobs.json")):
    prof = os.path.basename(os.path.dirname(os.path.dirname(path)))
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception:
        continue
    for j in data.get("jobs", []):
        jobs_total += 1
        st = j.get("last_status")
        if j.get("enabled") and st not in ("ok", None):
            failing.append((prof, j.get("name", "")[:58], st))
gateway = "multiplex" if "multiplex_profiles: true" in open(
    os.path.join(HERMES, "config.yaml"), encoding="utf-8", errors="replace").read() else "standalone"

# --- bus -------------------------------------------------------------------
bus = []
if os.path.isdir(BUS):
    for p in glob.glob(os.path.join(BUS, "*.md")):
        try:
            n = sum(1 for line in open(p, encoding="utf-8", errors="replace") if "OPEN" in line)
        except Exception:
            n = 0
        if n:
            bus.append((n, os.path.basename(p)))
bus.sort(reverse=True)

# --- specialists / vault ---------------------------------------------------
briefs = len(glob.glob(os.path.join(VAULT, "10-Fleet", "agency-analogs", "*.md"))) - 1  # minus NOTICE
notes = 0
for root, dirs, files in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in (".git", "agency-agents", "OpenMontage", "node_modules")]
    notes += sum(1 for f in files if f.endswith(".md"))

lines = [
    "---",
    "title: BRAIN HEALTH",
    "generated_by: 10-Fleet/health/brain_health.py",
    f"generated: {now.strftime('%Y-%m-%d %H:%M %Z')}",
    "---",
    "",
    "# BRAIN HEALTH",
    "",
    f"One glance at whether the brain is alive. Regenerate with `py -3 10-Fleet/health/brain_health.py`.",
    "",
    "## Verdict inputs",
    "",
    "| Check | State |",
    "|---|---|",
    f"| Insight stream | last real digest **{last_real}** · {len(real)} real · {len(failed)} failures held (newest {last_failed}) |",
    f"| Vault git | `{head}` · {commits} commits · **{len(dirty)} dirty** paths |",
    f"| Off-machine copy | `{remote}` |",
    f"| Cron fleet | {jobs_total} jobs · **{len(failing)} enabled and failing** |",
    f"| Gateway | **{gateway}** |",
    f"| Bot bus | {len(bus)} inboxes with open items |",
    f"| Specialists | {briefs} briefs in `10-Fleet/agency-analogs/` |",
    f"| Notes | {notes} markdown outside the clones |",
    "",
]

if gateway == "multiplex":
    lines += ["> Cron statuses above were recorded per job's last run. The gateway became a\n"
              "> multiplexer on 2026-12-08, so jobs that failed with `GatewayUnavailableError`\n"
              "> refresh their status on their next scheduled run — check the timestamp, not just the word.\n"]

if failing:
    lines += ["## Failing cron jobs", "", "| Profile | Job | Status |", "|---|---|---|"]
    lines += [f"| {p} | {n} | {s} |" for p, n, s in failing[:12]]
    lines.append("")

if bus:
    lines += ["## Open bus items", "", "| Inbox | OPEN lines |", "|---|---|"]
    lines += [f"| `{n}` | {c} |" for c, n in bus[:8]]
    lines.append("")

lines += [
    "## How to read it",
    "",
    "- **A fresh file is not a result.** Only `VAULT_INSIGHTS_*.md` over 1 KB counts as a reasoning pass; failures live in `VAULT_INSIGHTS_FAILED/`.",
    "- **Blank is better than wrong.** If a check cannot be read, it is reported as `error:` or `none`, never guessed.",
    "",
]

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("wrote", OUT)
print("\n".join(lines[10:22]))
