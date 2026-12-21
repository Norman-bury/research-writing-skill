# paper-write-zh 交付编排（Makefile 声明式）
#
# 设计原则见同目录 SKILL.md。核心：控制流在 make 里，不在模型脑子里。
# 模型只需运行 `make`，make 依赖图会强制 prepare -> write -> deliver 的顺序，
# 任何一步的产物或检查未过，都会停在最早未满足的那一步并打印修复指令。
#
# 状态即产物文件：不存在 handoff.json，不存在模型维护的 state.json。
# 阶段是否完成，由脚本检查 .workflow/ 下真实文件算出。
#
# 用法：
#   make prepare     只跑准备阶段检查
#   make write       跑到写作阶段检查（自动先要求 prepare 通过）
#   make deliver     跑到飞书交付（默认目标，自动串起前两阶段）
#   make status      打印三态结论 PASS / BLOCKED / DRAFT_ONLY
#   make clean       清理交付中间产物（不删正文与来源池）
#
# 可覆盖变量：make deliver TITLE="我的论文" MIN_CHARS=3000

SHELL := /bin/bash
.ONESHELL:
.PHONY: all prepare write deliver status clean help

# ---- 可配置变量 ----
WF          := .workflow
SCRIPTS     := scripts
TITLE       ?= 论文终稿
CITATION    ?= gbt7714_numeric
MIN_CHARS   ?= 800
MAX_CHARS   ?= 20000
MIN_SOURCES ?= 3
# 需要引用时可开启 URL 存在性校验；沙箱无外网只校验存在不校验可达。
REQUIRE_URL ?= 0
# 用户明确不要飞书时设为 1；status 与 deliver 会跳过飞书。
SKIP_LARK   ?= 0

# ---- 产物文件（即状态）----
META        := $(WF)/meta.json
SOURCE_POOL := $(WF)/source_pool.md
DRAFT       := $(WF)/paper_draft.md
FINAL       := $(WF)/paper_final.md
PREPARE_OK  := $(WF)/prepare_check.json
DRAFT_OK    := $(WF)/draft_check.json
LARK_OK     := $(WF)/lark_check.json
DOC_RESULT  := $(WF)/doc-result.json
DOC_FETCH   := $(WF)/doc_fetch.xml

URL_FLAG    := $(if $(filter 1,$(REQUIRE_URL)),--require-url,)

all: deliver

# ---- 阶段一：准备（读材料 + 来源核验）----
# 产物：meta.json、（需引用时）source_pool.md。检查通过写 prepare_check.json。
$(PREPARE_OK): $(META)
	@mkdir -p $(WF)
	@echo "=== [prepare] 校验任务元数据与来源池 ==="
	@python3 $(SCRIPTS)/check_prepare.py \
		--meta $(META) \
		--source-pool $(SOURCE_POOL) \
		--min-sources $(MIN_SOURCES) \
		$(URL_FLAG) \
		--write-report $(PREPARE_OK)
	@echo "[prepare] 通过"

$(META):
	@mkdir -p $(WF)
	@echo "❌ 缺少 $(META)"
	@echo "请创建 $(META)，示例："
	@echo '  {"mode":"draft","task_scope":"full_paper","paper_type":"journal",'
	@echo '   "discipline_branch":"technical","needs_citation":"yes",'
	@echo '   "output_target":"markdown_and_lark","citation_style":"gbt7714_numeric"}'
	@echo "需要引用时还需创建 $(SOURCE_POOL)，每条来源含题录与可访问 URL。"
	@exit 1

prepare: $(PREPARE_OK)

# ---- 阶段二：写作（蓝图 + 成稿）----
# 依赖 prepare 通过。产物：paper_draft.md。检查通过写 draft_check.json。
$(DRAFT_OK): $(PREPARE_OK) $(DRAFT)
	@echo "=== [write] 校验正文形态 ==="
	@python3 $(SCRIPTS)/check_draft.py \
		--input $(DRAFT) \
		--meta $(META) \
		--min-chars $(MIN_CHARS) \
		--max-chars $(MAX_CHARS) \
		--write-report $(DRAFT_OK)
	@echo "[write] 通过"

$(DRAFT): $(PREPARE_OK)
	@echo "❌ 缺少正文 $(DRAFT)"
	@echo "请把论文正文写入 $(DRAFT)：按学科结构分节，文献性判断带文内引用，"
	@echo "只用已核验来源，正文不残留 ** 加粗、emoji、AI 过程说明。"
	@exit 1

write: $(DRAFT_OK)

# ---- 阶段三：交付（清洁终稿 + 飞书 + 读回）----
# 终稿由检查通过的正文生成。这里做最小清洁：直接复制为 final，
# 深度清洁规则已在 check_draft 拦截，故终稿等同通过检查的正文。
$(FINAL): $(DRAFT_OK)
	@cp $(DRAFT) $(FINAL)
	@echo "[deliver] 终稿已生成 $(FINAL)"

# deliver：飞书全程纯 shell，无需模型中途调工具（lark-cli 已实测）。
# SKIP_LARK=1 时只生成终稿并判 status，不创建飞书。
# 注意：lark-cli 的 --content @file 要求相对路径，故创建文档一步 cd 进 .workflow；
# 该步放进子 shell (…) 隔离，避免 .ONESHELL 下 cd 影响后续行的路径基准。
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
	python3 $(SCRIPTS)/check_lark.py --xml $(DOC_FETCH) \
		--citation-style $(CITATION) --write-report $(LARK_OK); \
	echo ""; \
	echo "🎉 交付完成，文档链接：$$DOC_URL"
	python3 $(SCRIPTS)/status.py --workflow $(WF)

# ---- 三态结论 ----
status:
	@if [ "$(SKIP_LARK)" = "1" ]; then \
		python3 $(SCRIPTS)/status.py --workflow $(WF) --allow-lark-skip; \
	else \
		python3 $(SCRIPTS)/status.py --workflow $(WF); \
	fi

# 只清交付中间产物；保留 meta、来源池、正文、终稿，支持增量重跑。
clean:
	@rm -f $(PREPARE_OK) $(DRAFT_OK) $(LARK_OK) $(DOC_RESULT) $(DOC_FETCH)
	@echo "已清理交付中间产物，正文与来源池保留。"

help:
	@echo "make prepare | write | deliver | status | clean"
	@echo "变量：TITLE MIN_CHARS MAX_CHARS MIN_SOURCES REQUIRE_URL SKIP_LARK CITATION"
