#!/usr/bin/env bash
# vault-loop.sh — Buzzoni loop engine for HermesVault. Works from any bot/shell.
# Usage: vault-loop.sh capture|draft|review|commit|status <name>
set -euo pipefail
VAULT="C:/Users/jpana/Documents/HermesVault"
WT_BASE="$VAULT/10-Fleet/vault-loop/worktrees"
NAME="${2:-}"
DATE=$(date +%F)
GIT_ID="-c user.name=Leo-Bot -c user.email=<email>"

cmd="${1:-help}"
case "$cmd" in
  capture)
    [ -n "$NAME" ] || { echo "usage: vault-loop.sh capture <name>"; exit 1; }
    f="$VAULT/00-Inbox/${DATE}-${NAME}.md"
    [ -e "$f" ] && { echo "exists: $f"; exit 1; }
    cat > "$f" <<EOF
---
author: ${VAULT_LOOP_AUTHOR:-unknown-bot}
created: $DATE
supports: []
contradicts: []
supersedes: []
---

# $NAME

(captured $(date '+%F %H:%M')) — fill in context, sources, and the claim.
EOF
    echo "captured: $f" ;;
  draft)
    [ -n "$NAME" ] || { echo "usage: vault-loop.sh draft <name>"; exit 1; }
    mkdir -p "$WT_BASE"
    git -C "$VAULT" worktree add "$WT_BASE/$NAME" -b "loop/$NAME" 2>/dev/null \
      || git -C "$VAULT" worktree add "$WT_BASE/$NAME" "loop/$NAME"
    echo "worktree: $WT_BASE/$NAME (branch loop/$NAME) — edit here, live vault untouched" ;;
  review)
    [ -n "$NAME" ] || { echo "usage: vault-loop.sh review <name>"; exit 1; }
    wt="$WT_BASE/$NAME"
    [ -d "$wt" ] || { echo "no worktree $NAME — run draft first"; exit 1; }
    git -C "$wt" add -A
    diff=$(git -C "$wt" diff --cached --stat)
    if [ -z "$diff" ]; then echo "REVIEW: no changes in worktree"; exit 0; fi
    echo "$diff"
    echo "--- REVIEW CHECKLIST (10-Fleet/vault-loop/REVIEW_RULES.md) ---"
    git -C "$wt" diff --cached | grep -E '^\+[^+]' | grep -E -i \
      'author:|created:|supports:|contradicts:|supersedes:|\$[0-9]|[0-9]+%|review:' \
      | head -40 || true
    echo "A critic bot must read this diff against REVIEW_RULES.md and append the"
    echo "review: verdict to each draft note before 'vault-loop.sh commit $NAME'." ;;
  commit)
    [ -n "$NAME" ] || { echo "usage: vault-loop.sh commit <name>"; exit 1; }
    wt="$WT_BASE/$NAME"
    [ -d "$wt" ] || { echo "no worktree $NAME"; exit 1; }
    changed=$(git -C "$VAULT" diff --name-only main..."loop/$NAME" -- '*.md' | sed "s|^|$wt/|")
    [ -n "$changed" ] || { echo "nothing to commit on loop/$NAME"; exit 1; }
    pass=0
    for f in $changed; do grep -q "verdict: PASS" "$f" && pass=1; done
    [ $pass -eq 1 ] || { echo "BLOCKED: no 'verdict: PASS' in changed notes — run review first (gate: no commit without critic pass)"; exit 1; }
    git -C "$VAULT" add -A
    # drop live-vault uncommitted twins of files the loop branch carries (worktree version wins)
    for f in $(git -C "$wt" diff --name-only HEAD 2>/dev/null); do
      git -C "$VAULT" rm --cached -q -- "$f" 2>/dev/null || rm -f "$VAULT/$f"
    done
    git -C "$VAULT" merge --ff-only "loop/$NAME"
    git -C "$VAULT" worktree remove "$wt" --force
    git -C "$VAULT" branch -d "loop/$NAME"
    echo "committed to main: loop/$NAME" ;;
  status)
    echo "== worktrees =="; git -C "$VAULT" worktree list
    echo "== uncommitted in live vault =="; git -C "$VAULT" status --short | head -20 ;;
  *)
    echo "vault-loop.sh capture|draft|review|commit|status <name>"; exit 1 ;;
esac
