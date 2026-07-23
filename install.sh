#!/usr/bin/env bash
# devils-advocate installer
# Copies the skill into Claude's user skills directory and sets up the log folder.
set -e

SKILL_SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/skills/devils-advocate"
SKILL_DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/devils-advocate"

mkdir -p "$SKILL_DEST"
cp "$SKILL_SRC/SKILL.md" "$SKILL_DEST/SKILL.md"

mkdir -p "$HOME/.devils-advocate"
touch "$HOME/.devils-advocate/log.jsonl"

echo "devils-advocate installed to $SKILL_DEST"
echo "Trigger with: /devils-advocate, or say 'devil's advocate this' / 'stress-test this'"
echo "Levels: mild | standard | brutal (default: standard)"
echo "Stats:  python3 $(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/devils-advocate-stats.py"
