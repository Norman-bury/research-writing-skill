# paper-write-en 交付编排（Makefile 声明式）
#
# 设计原则见同目录 SKILL.md。核心：控制流在 make 里，不在模型脑子里。
# 模型只需运行 `make`，make 依赖图会强制 prepare -> write -> deliver 的顺序，
# 任何一步的产物或检查未过，都会停在最早未满足的那一步并打印修复指令。
#
# 状态即产物文件：不存在 handoff.json，不存在模型维护的 state.json。
# 阶段是否完成，由脚本检查 .workflow/ 下真实文件算出。
#
# 与中文侧的唯一实质差异：prepare 阶段的来源门是 verify_literature.py 的
# 真实性联网核验（Crossref/OpenAlex/Semantic Scholar 三源），只有 A/B 级、
# 通过 title/author/doi 校验的文献进 core_literature。无网时降级为结构校验。
#
# 用法：
#   make prepare     校验 meta + 候选文献验真
#   make write       校验英文正文（引用体例/章节顺序/词数）
#   make deliver     生成终稿、创建飞书、读回校验（默认目标）
#   make status      打印 PASS / BLOCKED / DRAFT_ONLY
#   make clean       清理交付中间产物
#
# 可覆盖变量：make deliver TITLE="My Paper" MIN_WORDS=4000 OFFLINE=1

SHELL := /bin/bash
.ONESHELL:
.PHONY: all prepare write deliver status clean help

# ---- 可配置变量 ----
WF          := .workflow
SCRIPTS     := scripts
TITLE       ?= Academic Paper
STYLE       ?= apa7
MIN_WORDS   ?= 300
MAX_WORDS   ?= 12000
MIN_CORE    ?= 1
# 强制离线验真（无外网或只想跑结构校验时设 1）。
OFFLINE     ?= 0
# 用户明确不要飞书时设为 1。
SKIP_LARK   ?= 0

# ---- 产物文件（即状态）----
META        := $(WF)/meta.json
CANDIDATES  := $(WF)/candidates.json
DRAFT       := $(WF)/paper_draft.md
FINAL       := $(WF)/paper_final.md
PREPARE_OK  := $(WF)/prepare_check.json
DRAFT_OK    := $(WF)/draft_check.json
LARK_OK     := $(WF)/lark_check.json
DOC_RESULT  := $(WF)/doc-result.json
DOC_FETCH   := $(WF)/doc_fetch.xml
REGISTRY    := $(SCRIPTS)/quality-registry.sample.json

OFFLINE_FLAG := $(if $(filter 1,$(OFFLINE)),--offline,)

all: deliver

# ---- 阶段一：准备（任务定位 + 候选文献验真）----
# 产物：meta.json、（需引用时）candidates.json。通过后写 prepare_check.json、verified_refs.json。
$(PREPARE_OK): $(META)
	@mkdir -p $(WF)
	@echo "=== [prepare] 校验元数据并对候选文献验真 ==="
	@python3 $(SCRIPTS)/check_prepare.py \
		--meta $(META) \
		--candidates $(CANDIDATES) \
		--workflow $(WF) \
		--min-core $(MIN_CORE) \
		--quality-registry $(REGISTRY) \
		$(OFFLINE_FLAG) \
		--write-report $(PREPARE_OK)
	@echo "[prepare] 通过"

$(META):
	@mkdir -p $(WF)
	@echo "❌ 缺少 $(META)"
	@echo "请创建 $(META)，示例："
	@echo '  {"task_scope":"full_paper","paper_type":"research_article",'
	@echo '   "citation_style":"apa7","needs_citation":"yes","output_target":"lark"}'
	@echo "需要引用时还需创建 $(CANDIDATES)：{\"references\":[{title,first_author,url,doi,...}]}。"
	@exit 1

prepare: $(PREPARE_OK)

# ---- 阶段二：写作（英文正文成稿）----
$(DRAFT_OK): $(PREPARE_OK) $(DRAFT)
	@echo "=== [write] 校验英文正文形态 ==="
	@python3 $(SCRIPTS)/check_draft.py \
		--input $(DRAFT) \
		--meta $(META) \
		--min-words $(MIN_WORDS) \
		--max-words $(MAX_WORDS) \
		--write-report $(DRAFT_OK)
	@echo "[write] 通过"

$(DRAFT): $(PREPARE_OK)
	@echo "❌ 缺少正文 $(DRAFT)"
	@echo "请把英文论文正文写入 $(DRAFT)：按 subskill 各 guide 的章节顺序，"
	@echo "只用已验真文献，文内引用用作者-年份或编号，文末 References 按体例，"
	@echo "正文为连贯论述不用列表，不残留验真中间字段。"
	@exit 1

write: $(DRAFT_OK)

# ---- 阶段三：交付（终稿 + 飞书 + 读回）----
$(FINAL): $(DRAFT_OK)
	@cp $(DRAFT) $(FINAL)
	@echo "[deliver] 终稿已生成 $(FINAL)"

# deliver：飞书全程纯 shell。cd 隔离进子 shell，避免 .ONESHELL 下污染后续行路径。
deliver: $(FINAL)
	@set -euo pipefail
	if [ "$(SKIP_LARK)" = "1" ]; then \
		echo "=== [deliver] 用户跳过飞书，仅生成终稿 ==="; \
		python3 $(SCRIPTS)/status.py --workflow $(WF) --allow-lark-skip; \
		exit 0; \
	fi
	echo "=== [deliver] 创建飞书文档 ==="
	( cd $(WF) && lark-cli docs +create --title "$(TITLE)" --doc-format markdown --content @paper_final.md --json > doc-result.json )
	DOC_ID=$$(jq -r '.data.document.document_id' $(DOC_RESULT)); \
	DOC_URL=$$(jq -r '.data.document.url' $(DOC_RESULT)); \
	if [ -z "$$DOC_ID" ] || [ "$$DOC_ID" = "null" ]; then \
		echo "❌ 飞书文档创建失败，检查 lark-cli 登录与 $(DOC_RESULT)"; exit 1; \
	fi; \
	echo "[deliver] 文档已创建：$$DOC_URL"; \
	echo "=== [deliver] 设置公开权限 ==="; \
	lark-cli drive permission.public patch --token $$DOC_ID --type docx \
		--data '{"external_access": true, "link_share_entity": "anyone_readable"}' --yes > /dev/null; \
	echo "=== [deliver] 读回校验 ==="; \
	lark-cli docs +fetch --api-version v2 --doc "$$DOC_URL" --doc-format xml > $(DOC_FETCH); \
	python3 $(SCRIPTS)/check_lark.py --xml $(DOC_FETCH) --write-report $(LARK_OK); \
	echo ""; \
	echo "🎉 交付完成，文档链接：$$DOC_URL"
	python3 $(SCRIPTS)/status.py --workflow $(WF)

status:
	@if [ "$(SKIP_LARK)" = "1" ]; then \
		python3 $(SCRIPTS)/status.py --workflow $(WF) --allow-lark-skip; \
	else \
		python3 $(SCRIPTS)/status.py --workflow $(WF); \
	fi

clean:
	@rm -f $(PREPARE_OK) $(DRAFT_OK) $(LARK_OK) $(DOC_RESULT) $(DOC_FETCH) $(WF)/verified_refs.json $(WF)/verification_report.json
	@echo "已清理交付中间产物，正文与候选文献保留。"

help:
	@echo "make prepare | write | deliver | status | clean"
	@echo "变量：TITLE STYLE MIN_WORDS MAX_WORDS MIN_CORE OFFLINE SKIP_LARK"
