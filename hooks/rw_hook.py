#!/usr/bin/env python3
"""rw_hook.py — 条件式、跨平台轻量 Hook 处理器（仅在检测到 <PROJECT>/.paper/meta.json 时生效）。
无 .paper/ 项目时静默退出 0（零 token 污染，严格遵循渐进式披露）。

用法：
  python3 hooks/rw_hook.py session-start
  python3 hooks/rw_hook.py post-edit
"""
import json
import os
import re
import sys
from pathlib import Path

HOOKS_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = HOOKS_DIR.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

RE_CONTAMINATION = re.compile(
    r"(?:###\s*(?:人工复核项|跳过的高风险项|未修改但可疑项)|回填模板|讨论提示|请用户替换|this section is a template)"
)
RE_HALF = re.compile(r"([一-鿿）》」』】])\s*([,;:])\s*([一-鿿（《「『【])")
RE_CJKSPACE = re.compile(r"(?:[一-鿿][ \t]+[A-Za-z0-9]|[A-Za-z0-9][ \t]+[一-鿿])")


def _read_stdin_json():
    try:
        if sys.stdin is None or sys.stdin.isatty():
            return {}
        raw = sys.stdin.read().strip()
        if not raw:
            return {}
        data = json.loads(raw)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _find_paper_root(start_path: Path, max_up=4):
    cur = start_path.resolve()
    if cur.is_file():
        cur = cur.parent
    for _ in range(max_up + 1):
        if (cur / ".paper" / "meta.json").is_file():
            return cur
        if cur.parent == cur:
            break
        cur = cur.parent
    return None


def _emit_context(event_name: str, text: str):
    if not text:
        return
    if os.environ.get("CLAUDE_PLUGIN_ROOT") and not os.environ.get("CURSOR_PLUGIN_ROOT"):
        out = {
            "hookSpecificOutput": {
                "hookEventName": event_name,
                "additionalContext": text,
            }
        }
    else:
        out = {"additional_context": text}
    sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")


def _tail_chapter_memory(mem_path: Path, max_headings=2):
    if not mem_path.is_file():
        return []
    headings = []
    for ln in mem_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = ln.strip()
        if s.startswith("## "):
            headings.append(s[3:].strip())
    return headings[-max_headings:]


def handle_session_start():
    payload = _read_stdin_json()
    cwd = Path(payload.get("cwd") or os.getcwd())
    root = _find_paper_root(cwd)
    if not root:
        return 0

    try:
        meta = json.loads((root / ".paper" / "meta.json").read_text(encoding="utf-8"))
    except Exception:
        return 0

    state_path = root / ".paper" / "state.json"
    overall = "DRAFT_ONLY"
    chapters_brief = []
    if state_path.is_file():
        try:
            st = json.loads(state_path.read_text(encoding="utf-8"))
            overall = st.get("overall", "DRAFT_ONLY")
            for k, v in list(st.get("chapters", {}).items())[-3:]:
                chapters_brief.append(f"{Path(k).name}:{v.get('stage','planned')}")
        except Exception:
            pass

    recent_mem = _tail_chapter_memory(root / ".paper" / "chapter-memory.md")
    lines = [
        f"[research-writing 交接卡] 检测到论文项目：{meta.get('title', root.name)}（路径：{root.name}）",
        f"- 配置：lang={meta.get('lang','zh')} | genre={meta.get('genre','journal_conf')} | discipline={meta.get('discipline','stem')} | style={meta.get('citation_style','')} | profile={meta.get('gate_profile','light')}",
        f"- 门禁总态：{overall}" + (f" | 章节状态：{', '.join(chapters_brief)}" if chapters_brief else ""),
    ]
    if recent_mem:
        lines.append(f"- 最近跨章记忆：{'；'.join(recent_mem)}")
    lines.append(
        "- 若本轮继续推进论文写作/审校，请先按需读取 `.paper/core-facts.md`、`.paper/kb-index.md` 与 `.paper/chapter-memory.md`，完章统一运行 `python3 scripts/rw.py check`。（若本轮与论文无关，直接忽略本卡片。）"
    )
    _emit_context("SessionStart", "\n".join(lines))
    return 0


def _is_tracked_draft(file_path: Path, root: Path, meta: dict):
    patterns = meta.get("draft_paths") or ["chapters/*.md"]
    target = file_path.resolve()
    for pat in patterns:
        for cand in root.glob(pat):
            if cand.is_file() and cand.resolve() == target:
                return True
    return False


def _mask_line_fast(line: str):
    s = re.sub(r"^\s*(?:[-*+]\s+|[0-9]+[\.、]\s+)", "", line)
    s = re.sub(r"\$[^$\n]+\$|`[^`\n]+`|!\[[^\]]*\]\([^)]+\)|https?://\S+", "§", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\\cite[a-z]*\*?(?:\[[^\]]*\])?\{[^}]+\}|\[@[A-Za-z0-9_\-]+\]|\[\d{1,3}(?:\s*[-–,]\s*\d{1,3})*\]", "§", s)
    return s


def handle_post_edit():
    payload = _read_stdin_json()
    tool_input = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else {}
    raw_fp = tool_input.get("file_path") or payload.get("file_path")
    if not raw_fp:
        return 0
    fp = Path(raw_fp)
    if not fp.is_file() or fp.suffix.lower() != ".md" or ".paper" in fp.parts:
        return 0

    root = _find_paper_root(fp)
    if not root:
        return 0
    try:
        meta = json.loads((root / ".paper" / "meta.json").read_text(encoding="utf-8"))
    except Exception:
        return 0
    if not _is_tracked_draft(fp, root, meta):
        return 0

    text = fp.read_text(encoding="utf-8", errors="ignore")
    issues = []
    if RE_CONTAMINATION.search(text):
        issues.append("检测到正文混入审计栏或过程模板提示")

    if meta.get("lang", "zh") == "zh":
        half_cnt = cjk_cnt = 0
        in_code = in_math = False
        for raw in text.splitlines():
            s = raw.strip()
            if s.startswith("```"):
                in_code = not in_code
                continue
            if s.startswith("$$"):
                in_math = not in_math
                continue
            if in_code or in_math or not s or s.startswith(("#", "![", "|", ">")) or re.match(r"^\[\d+\]\s+", s):
                continue
            masked = _mask_line_fast(s)
            if RE_HALF.search(masked):
                half_cnt += 1
            if RE_CJKSPACE.search(masked):
                cjk_cnt += 1
        if half_cnt:
            issues.append(f"中文夹半角标点×{half_cnt}行")
        if cjk_cnt:
            issues.append(f"中英/中数夹空格×{cjk_cnt}行")

    if issues:
        _emit_context(
            "PostToolUse",
            f"[research-writing 快检提示] {fp.name}：{'；'.join(issues)}（完章请运行 `python3 scripts/rw.py check` 做全量核验）。",
        )
    return 0


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "session-start"
    if mode == "session-start":
        return handle_session_start()
    if mode == "post-edit":
        return handle_post_edit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
