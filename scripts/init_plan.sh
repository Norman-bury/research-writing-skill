#!/usr/bin/env bash
set -euo pipefail

# Bootstrap <PROJECT>/.paper/ via scripts/kb_init.py
# Usage: bash scripts/init_plan.sh [project_root] [extra kb_init args...]

PROJECT_ROOT="${1:-$(pwd)}"
shift || true
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

python3 "$SCRIPT_DIR/kb_init.py" "$PROJECT_ROOT" "$@"
