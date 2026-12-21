# 科研写作技能 v4 门禁驱动（状态即文件，只认 make）
# 用法：make -C <skill目录> PROJECT=<论文项目目录> [prepare|write|review|status|scan|ab]
PYTHON ?= python3
PROJECT ?= .
SKILL := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))

.PHONY: prepare write review status scan ab deliver
prepare:
	$(PYTHON) $(SKILL)scripts/gate.py prepare --project $(PROJECT)
write:
	$(PYTHON) $(SKILL)scripts/gate.py write --project $(PROJECT)
review:
	$(PYTHON) $(SKILL)scripts/gate.py review --project $(PROJECT)
status:
	$(PYTHON) $(SKILL)scripts/gate.py status --project $(PROJECT)
scan:
	$(PYTHON) $(SKILL)scripts/thesis_scan.py $(PROJECT)/chapters/*.md
ab:
	$(PYTHON) $(SKILL)scripts/run_ab.py $(SKILL)regression/cases --out $(PROJECT)/.workflow/ab
deliver:
	@echo "BLOCKED: docx 合稿交付在 P5 阶段启用；当前只交付 md 工作稿 + 检查报告。"
