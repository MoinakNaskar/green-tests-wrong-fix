#!/usr/bin/env bash
# Runs the full study: each tool x each prompt x 3 trials x 10 tasks.
# Safe to stop and re-run: finished runs are skipped.
set -euo pipefail
cd "$(dirname "$0")"
TRIALS="${TRIALS:-3}"

python3 harness/bench.py verify

if command -v claude >/dev/null; then
  python3 harness/bench.py run --agent claude --prompt terse --trials "$TRIALS"
  python3 harness/bench.py run --agent claude --prompt spec  --trials "$TRIALS"
else
  echo "claude not found, skipping Claude Code"
fi

if command -v codex >/dev/null; then
  python3 harness/bench.py run --agent codex --prompt terse --trials "$TRIALS"
  python3 harness/bench.py run --agent codex --prompt spec  --trials "$TRIALS"
else
  echo "codex not found, skipping Codex"
fi

python3 harness/bench.py run --agent baseline --label baseline-minimal-patch --trials 1
python3 harness/bench.py report
