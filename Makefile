# 科研写作技能门禁驱动（状态即文件，统一基于 <PROJECT>/.paper/）
# 用法：make -C <skill目录> PROJECT=<论文项目目录> [init|prepare|write|review|status|scan|ab|deliver|test]
PYTHON ?= python3
PROJECT ?= .
PROFILE ?=
SKILL := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
PROFILE_FLAG := $(if $(PROFILE),--profile $(PROFILE),)

.PHONY: init prepare write review status scan ab deliver test

init:
	$(PYTHON) $(SKILL)scripts/kb_init.py $(PROJECT)

prepare:
	$(PYTHON) $(SKILL)scripts/gate.py prepare --project $(PROJECT) $(PROFILE_FLAG)

write:
	$(PYTHON) $(SKILL)scripts/gate.py write --project $(PROJECT) $(PROFILE_FLAG)

review:
	$(PYTHON) $(SKILL)scripts/gate.py review --project $(PROJECT) $(PROFILE_FLAG)

status:
	$(PYTHON) $(SKILL)scripts/gate.py status --project $(PROJECT) $(PROFILE_FLAG)

scan:
	$(PYTHON) $(SKILL)scripts/thesis_scan.py $(PROJECT)/chapters/*.md $(PROFILE_FLAG)

ab:
	$(PYTHON) $(SKILL)scripts/run_ab.py $(SKILL)regression/cases --out $(PROJECT)/.paper/ab

deliver:
	$(PYTHON) $(SKILL)scripts/gate.py prepare --project $(PROJECT) $(PROFILE_FLAG) && \
	$(PYTHON) $(SKILL)scripts/gate.py write --project $(PROJECT) $(PROFILE_FLAG) --submission && \
	$(PYTHON) $(SKILL)scripts/gate.py review --project $(PROJECT) $(PROFILE_FLAG) --submission && \
	$(PYTHON) $(SKILL)scripts/gate.py status --project $(PROJECT) $(PROFILE_FLAG)

test:
	$(PYTHON) $(SKILL)scripts/check_integrity.py && $(PYTHON) -m unittest discover -s $(SKILL)tests -v
