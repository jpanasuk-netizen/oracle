# nightly_reason.py — vault reasoning loop (Cyril's "Vellum" equivalent, $0)
# Runs nightly via Hermes cron -> a model reads the Obsidian vault, writes the morning digest.
#
# 2026-11-01: grok.exe hangs (OIDC or load) can outlive subprocess.run's timeout:
# on Windows the killed grok.exe leaves child processes holding the stdout pipe,
# so communicate() never drains and the whole cron job dies with no digest.
# Fix: Popen + taskkill /F /T (tree-kill) on timeout; treat timeout as retryable.
#
# 2026-12-08 (Buffy): the loop was lying. On a 402 it wrote a 297-byte "insight"
# into insights/ and 00-Shared/, then exited 0, so cron reported the job healthy.
# 14 fake digests accumulated (2026-09-11 .. 2026-12-08). Now:
#   - a failed run writes NOTHING into the insight stream; it writes to
#     insights/_failed/<date>.md and 00-Shared/VAULT_INSIGHTS_FAILED/<date>.md
#   - it exits 2, so the cron job shows an error instead of "ok"
#   - a successful run is also checked for provider-error text before it is saved
#   - TANDEM: if Grok Build is out (402/credit), the same prompt runs through the
#     local Hermes agent (`hermes -z`). Either engine produces a real digest; only
#     if both fail does the night fail closed.
import subprocess, datetime, os, sys

VAULT = r"D:\noirevalut\noire"
VAULTH = r"C:\Users\jpana\Documents\HermesVault\00-Shared"
GROK = r"C:\Users\jpana\.grok\bin\grok.exe"
HERMES = r"C:\Users\jpana\AppData\Local\hermes\bin\hermes.exe"
GROK_TIMEOUT = 1500  # 25 min — Nov 1 healthy pass took 1020s; 480s killed slow-but-healthy passes
HERMES_TIMEOUT = 1200
today = datetime.date.today().isoformat()

prompt = f'''Nightly vault reasoning pass (the house "Dreaming" layer).
1. Read GROK.md rules in this directory first.
2. Process any NEW files in raw/ into wiki/ per the ingestion procedure.
3. Then reason ACROSS the whole wiki/: find 3-5 connections between notes that no single note states (patterns, contradictions, missed implications). Only real connections backed by note content — no invention.
4. Write the digest to insights/{today}.md with sections: NEW NOTES PROCESSED / CROSS-CONNECTIONS / CONTRADICTIONS OR GAPS / TOMORROW'S SUGGESTED ACTION (one line each, tied to a note).
5. Print the digest.
'''
err = ""

# Provider error text that must never be stored as if it were reasoning.
ERROR_MARKERS = ("402 Payment Required", "usage balance exhausted", "401 Unauthorized",
                 "Authentication failed", "rate limit exceeded", "insufficient credits")


def run_cmd(cmd, timeout_s):
    """Run a CLI; on timeout, tree-kill so grandchildren release the pipes."""
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, encoding="utf-8", errors="replace", cwd=VAULT)
    try:
        out, errp = proc.communicate(timeout=timeout_s)
        return out, errp, proc.returncode
    except subprocess.TimeoutExpired:
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
        try:
            proc.communicate(timeout=10)
        except Exception:
            pass
        return "", "TIMEOUT after %ss (tree-killed)" % timeout_s, 124


def is_bad(body):
    low = (body or "").lower()
    return any(m.lower() in low for m in ERROR_MARKERS)


def write_failure(reason):
    """Record the failure OUTSIDE the insight stream, then exit non-zero."""
    body = (f"# Vault insights FAILED — {today}\n\n"
            f"**No insight was produced.** {reason}\n\n"
            f"Both engines were tried: Grok Build and the local Hermes agent. "
            f"This file is a failure record, not analysis.\n"
            f"Nothing was written to insights/{today}.md or 00-Shared/VAULT_INSIGHTS_{today}.md on purpose.\n")
    for d, name in ((os.path.join(VAULT, "insights", "_failed"), f"{today}.md"),
                    (os.path.join(VAULTH, "VAULT_INSIGHTS_FAILED"), f"{today}.md")):
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            f.write(body)
    print("INSIGHT RUN FAILED — no digest written. " + reason)
    sys.exit(2)


engines = [
    ("grok", [GROK, "--always-approve", "--output-format", "plain", "-p", prompt], GROK_TIMEOUT),
    ("hermes", [HERMES, "-z", prompt], HERMES_TIMEOUT),
]
winner, body = None, ""
for name, cmd, timeout_s in engines:
    out, errp, rc = run_cmd(cmd, timeout_s)
    text = (out or "").strip()
    if rc == 0 and len(text) >= 200 and not is_bad(text):
        winner, body = name, text
        break
    err += f"[{name}] rc={rc}: {(errp or out or 'no output').strip()[-220:]} | "

if not winner:
    write_failure("no engine produced a digest. " + err.strip())

if not body.startswith("#"):
    body = f"# Vault insights — {today}\n\n" + body
elif f"# Vault insights — {today}" not in body[:80]:
    body = f"# Vault insights — {today}\n\n" + body
if winner == "hermes":
    body = body.replace("\n\n", "\n\n**Engine: Hermes fallback (Grok Build unavailable).**\n\n", 1)

digest_path = os.path.join(VAULT, "insights")
os.makedirs(digest_path, exist_ok=True)
with open(os.path.join(digest_path, f"{today}.md"), "w", encoding="utf-8") as f:
    f.write(body + "\n")
# mirror to HermesVault shared core (same full body)
os.makedirs(VAULTH, exist_ok=True)
with open(os.path.join(VAULTH, f"VAULT_INSIGHTS_{today}.md"), "w", encoding="utf-8") as f:
    f.write(body + "\n")
print("digest written:", today, "| engine:", winner, "| file chars:", len(body))
