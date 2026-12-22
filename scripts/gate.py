#!/usr/bin/env python3
"""gate.py — 向后兼容薄封装，转发至统一 CLI `scripts/rw.py`。
新项目建议直接使用：python3 scripts/rw.py check <PROJECT> [--stage ...]
"""
import argparse
import json
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import rw


def main():
    ap = argparse.ArgumentParser(description="Compatibility shim forwarding stage gate checks to scripts/rw.py.")
    ap.add_argument("stage", choices=["prepare", "write", "review", "status"])
    ap.add_argument("--project", required=True)
    ap.add_argument("--profile", choices=["light", "strict"], default=None)
    ap.add_argument("--submission", action="store_true")
    a = ap.parse_args()
    if a.stage == "status":
        print(json.dumps(rw.get_status(a.project, a.profile), ensure_ascii=False))
        return 0
    ok, results, state = rw.run_check(a.project, stage=a.stage, profile_override=a.profile, submission=a.submission)
    rw._print_check_human(results, state)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
