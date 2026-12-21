---
name: verification
description: Use before claiming any chapter, revision, literature check, or skill change is complete - requires executing concrete verification scripts and inspecting real outputs before stating PASS
allowed-tools: Read, Bash, Grep
---

# 客观验证机制（Verification）

**声称完成而没有运行验证并读取真实输出，就是未验证的猜测。**

## 1. 验证五步门控

在向用户报告“通过 / 完成 / 无误”之前，必须按序执行：
1. **明确证据**：确认哪条命令或核验动作能证明该声称；
2. **真实执行**：在当前工作区实际运行完整命令（不凭记忆脑补结果）；
3. **读取全文**：检查退出码与完整 stdout/stderr；
4. **对照判断**：若任一项失败或跳过，如实报告 `BLOCKED` / `DRAFT_ONLY` 与具体失败项；
5. **呈现证据**：在交付说明中列出实际执行的命令与关键输出摘要。

## 2. 场景与必跑验证映射

| 声称类型 | 必须运行的客观验证 | 绝不接受的借口 |
| :--- | :--- | :--- |
| 项目准备就绪 | `python3 scripts/gate.py prepare --project <P>` 输出 `PASS` | “信息已经聊清楚了” |
| 章节正文达标 | `python3 scripts/gate.py write --project <P>` 输出 `PASS` + 字数与口径核对 | “读起来挺通顺的” |
| 去 AI 味零事实损伤 | `python3 scripts/protected_diff.py old.md new.md [--lock <P>/.paper/lock-terms.txt]` 返回 `0` | “我改的时候很小心” |
| 顺序引文编号无错 | `python3 scripts/cite_number.py <draft.md> --refs <P>/.paper/refs.json --check` 返回 `0` | “我数过应该是对的” |
| 外部文献真实可核 | `python3 scripts/verify_literature.py <P>/.paper/candidates.json --out <P>/.paper/verified_refs.json`（离线加 `--offline` 并显式声明未联网） | “这些都是经典论文” |
| 审校与交付就绪 | `python3 scripts/gate.py review --project <P>` 与 `gate.py status` 均 `PASS` | “应该没什么大问题” |
| 本 Skill 仓库改造完成 | `python3 scripts/check_integrity.py && python3 -m unittest discover -s tests -v` 全绿 | “文件都已经写好了” |

> Windows PowerShell 环境下，项目质量门亦兼容运行 `powershell -ExecutionPolicy Bypass -File scripts/research_quality_gate.ps1 -ProjectPath <P>`。

## 3. 禁止触发的危险念头（Red Flags）
出现以下措辞或想法时立刻停下补跑验证：
- “应该已经好了”“大概率没问题”“看起来完整”；
- “刚才跑过，小改了一行不用重跑”（任何写后编辑都会使旧的 `PASS` 失效）；
- “子代理说已经全通过了”（主代理须独立核验关键输出文件与命令退出码）。
