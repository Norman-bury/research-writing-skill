#!/usr/bin/env python3
"""Comprehensive stdlib unittest suite for research-writing-skill CLI, scanners, and conditional hooks."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
HOOKS = ROOT / "hooks"


def run_py(script, *args, cwd=None, env=None, stdin_text=None):
    full_env = os.environ.copy()
    if env:
        full_env.update(env)
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=True,
        text=True,
        input=stdin_text,
        cwd=cwd or str(ROOT),
        env=full_env,
    )


def make_minimal_docx(path: Path, paragraphs, rows=None):
    body_parts = []
    for para in paragraphs:
        body_parts.append(f"<w:p><w:r><w:t>{para}</w:t></w:r></w:p>")
    if rows:
        tr_xml = []
        for row in rows:
            tcs = "".join(f"<w:tc><w:p><w:r><w:t>{c}</w:t></w:r></w:p></w:tc>" for c in row)
            tr_xml.append(f"<w:tr>{tcs}</w:tr>")
        body_parts.append(f"<w:tbl>{''.join(tr_xml)}</w:tbl>")
    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{''.join(body_parts)}</w:body></w:document>"
    )
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", doc_xml.encode("utf-8"))


class TestThesisScan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, content):
        p = self.dir / name
        p.write_text(content, encoding="utf-8")
        return str(p)

    def test_math_vector_not_misflagged_as_citeorder(self):
        f = self.write("math_vec.md", "模型在编码端设定多尺度下采样步长$r=[4,4,2,2]$与隐藏维度$d=128$，测试集准确率达92.4%。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "gbt7714_numeric")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)

    def test_real_citeorder_break_still_caught(self):
        f = self.write("bad_cite.md", "已有方法对非平稳噪声适应性不足[3]，后续研究提出自适应滤波[1]。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "gbt7714_numeric")
        self.assertEqual(r.returncode, 1)
        self.assertIn("引文顺序断裂", r.stdout)

    def test_multichapter_ordered_citeorder_does_not_false_fail_ch2(self):
        f1 = self.write("ch1.md", "前期研究建立了基础理论框架[1]，随后引入频域分解[2]。\n")
        f2 = self.write("ch2.md", "本章基于文献[2]扩展实验数据，并参考多尺度基准[3]。\n")
        r = run_py("thesis_scan.py", f1, f2, "--lang", "zh", "--citation-style", "gbt7714_numeric")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)
        self.assertNotIn("[引文顺序断裂", r.stdout)

    def test_cite_range_expansion_valid(self):
        f = self.write("range_cite.md", "前人工作围绕周期建模展开[1-3]，并在近期扩展至多通道结构[4]。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "gbt7714_numeric")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_body_paragraph_starting_with_table_is_scanned(self):
        f = self.write(
            "table_body.md",
            "表6展示了本文模型与基线的对比结果。首先，本文方法召回率更高。其次，误报率下降。综上所述，本文方法具有重要意义。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("机械过渡词", r.stdout)
        self.assertIn("段末空洞拔高", r.stdout)

    def test_standalone_caption_tables_blockquotes_and_keywords_skipped(self):
        f = self.write(
            "skip_nonprose.md",
            "关键词：异常检测；周期编码；低秩约束；质量控制；时序建模\n\n"
            "> 引注说明：此处含甲、乙、丙、丁、戊五项历史摘录。\n\n"
            "| 指标 | A、B、C、D、E |\n| :--- | :--- |\n| 值 | 1; 2; 3 |\n\n"
            "表 6 不同模型在测试集上的性能对比\n\n"
            "本文方法在四个指标上均优于基线模型。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)

    def test_english_body_starting_with_figure_is_scanned(self):
        f = self.write(
            "en_fig_body.md",
            "Figure 3 shows the ablation results. It is worth noting that our method delves into a pivotal tapestry.\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "en", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("空壳强调句", r.stdout)
        self.assertIn("英文AI-tell聚簇", r.stdout)

    def test_w08_name_restates_function_zh_and_en(self):
        f1 = self.write("w08_zh.md", "特征提取模块用于提取特征，以提升后续分类器的泛化能力。\n")
        self.assertEqual(run_py("thesis_scan.py", f1, "--lang", "zh", "--profile", "strict").returncode, 1)
        f2 = self.write("w08_en.md", "The feature extraction module extracts feature representations from raw sequences.\n")
        self.assertEqual(run_py("thesis_scan.py", f2, "--lang", "en", "--profile", "strict").returncode, 1)

    def test_w09_paper_by_paper_enumeration_detected(self):
        f = self.write("w09.md", "张明等[1]提出了线性滤波方案。李华等[2]设计了卷积检测网络。王强等[3]构建了多尺度注意机制。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("罗列无对比", r.stdout)

    def test_long_multipanel_caption_and_english_term_breath_weighting(self):
        f = self.write(
            "caption_breath.md",
            "图1.1 典型实验场景下的多子图演化对比：（a）原始序列特征；（b）频域分解趋势；（c）重构残差分布；（d）跨设备迁移结果\n\n"
            "研究表明，Siamese Earthquake Transformer模型在低信噪比条件下能够保持稳定检出。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)

    def test_halfwidth_punctuation_and_cjkspace_hard_gates(self):
        f_half = self.write("half.md", "该方法在训练阶段引入周期约束,并采用平滑正则化。\n")
        self.assertEqual(run_py("thesis_scan.py", f_half, "--lang", "zh", "--profile", "light").returncode, 1)

        f_sp = self.write("sp.md", "本文采用 Transformer 模型测试 1200 条记录。\n")
        r_sp = run_py("thesis_scan.py", f_sp, "--lang", "zh", "--profile", "light")
        self.assertEqual(r_sp.returncode, 1)
        self.assertIn("中英/中数夹空格·硬闸", r_sp.stdout)

        f_ok = self.write("sp_ok.md", "本文采用Transformer模型在15 min尺度下测试1200条样本，隐藏维度为$d=128$。\n")
        self.assertEqual(run_py("thesis_scan.py", f_ok, "--lang", "zh", "--profile", "strict").returncode, 0)

    def test_medical_uppercase_P_value_and_latex_p_value_and_tail(self):
        f1 = self.write("sig_p.md", "回归系数为0.061（$p < 0.01$），方向与统计显著性保持不变。\n")
        self.assertEqual(run_py("thesis_scan.py", f1, "--lang", "zh", "--citation-style", "author_year").returncode, 0)
        f2 = self.write("med_p.md", "暴露组较对照组风险显著升高（OR=1.84，P=0.016）。\n")
        self.assertEqual(run_py("thesis_scan.py", f2, "--lang", "zh").returncode, 0)
        f3 = self.write("tail.md", "该异常识别框架具有重要的理论与现实意义。\n")
        self.assertEqual(run_py("thesis_scan.py", f3, "--lang", "zh", "--profile", "strict").returncode, 1)


class TestProtectedDiff(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, content):
        p = self.dir / name
        p.write_text(content, encoding="utf-8")
        return str(p)

    def test_identical_protected_spans_pass_with_comments_in_lock(self):
        lock = self.write("lock.txt", "# comment\n\nHarmonicNet\nCWRU\n")
        old = self.write("old.md", "Notably, HarmonicNet leverages $T=512$ and $r=[4,4,2,2]$ on CWRU, reaching 94.6\\% with \\citep{smith2023} ($p < 0.01$).\n")
        new = self.write("new.md", "On CWRU, HarmonicNet uses $T=512$ and $r=[4,4,2,2]$, achieving 94.6\\% ($p < 0.01$) \\citep{smith2023}.\n")
        self.assertEqual(run_py("protected_diff.py", old, new, "--lock", lock).returncode, 0)

    def test_changed_number_or_term_or_author_year_fails(self):
        old = self.write("o2.md", "The F1-score reaches 94.6\\% under \\citep{smith2023} (Miller & Chen, 2022).\n")
        new = self.write("n2.md", "The F1-score reaches 94.8\\% under \\citep{smith2023} (Miller & Chen, 2023).\n")
        self.assertEqual(run_py("protected_diff.py", old, new).returncode, 1)

        lock = self.write("lock2.txt", "HarmonicNet\n")
        o4 = self.write("o4.md", "HarmonicNet achieves stable recall.\n")
        n4 = self.write("n4.md", "The network achieves stable recall.\n")
        self.assertEqual(run_py("protected_diff.py", o4, n4, "--lock", lock).returncode, 1)

    def test_english_word_after_number_not_misparsed_as_unit(self):
        old = self.write("o5.md", "实验在 3200 个样本与 10 个模型上完成验证，窗口跨度 5 天。\n")
        new = self.write("n5.md", "Evaluation covers 3200 samples across 10 models over 5 days.\n")
        self.assertEqual(run_py("protected_diff.py", old, new).returncode, 0)


class TestCiteNumber(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / ".paper").mkdir()
        (self.dir / ".paper" / "refs.json").write_text(
            json.dumps(
                {
                    "b_ref": {"bib": "Li H. Second work[J]. J. Test, 2023, 10(2): 12-20.", "source": "papers/li2023.pdf"},
                    "a_ref": "Zhang M. First work[J]. J. Test, 2024, 11(1): 1-11.",
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_first_appearance_numbering_mixed_string_and_dict_refs(self):
        draft = self.dir / "draft.md"
        draft.write_text("前人工作探讨了周期建模[@b_ref][@a_ref]，后续又扩展了应用[@b_ref]。\n", encoding="utf-8")
        out_md = self.dir / "numbered.md"
        out_bib = self.dir / "bib.md"
        r = run_py("cite_number.py", str(draft), "--style", "ieee", "--out", str(out_md), "--bib", str(out_bib))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("[1], [2]", out_md.read_text(encoding="utf-8"))
        self.assertTrue(out_bib.read_text(encoding="utf-8").startswith("[1] Li H."))

    def test_unknown_key_fails_check(self):
        d = self.dir / "bad.md"
        d.write_text("该方法参考了未登记文献[@missing_ref]。\n", encoding="utf-8")
        r = run_py("cite_number.py", str(d), "--check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("未知引文 key", r.stdout)

    def test_multichapter_cite_check_no_false_reset(self):
        c1 = self.dir / "c1.md"
        c2 = self.dir / "c2.md"
        c1.write_text("方法见前人工作[1][2]。\n", encoding="utf-8")
        c2.write_text("延续文献[2]并补充基准[3]。\n", encoding="utf-8")
        r = run_py("cite_number.py", str(c1), str(c2), "--check")
        self.assertEqual(r.returncode, 0, r.stdout)


class TestRwCliAndKbAudit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proj = Path(self.tmp.name) / "demo_thesis"
        self.proj.mkdir()
        (self.proj / "data").mkdir()
        (self.proj / "data" / "eval_summary.csv").write_text("metric,val\nf1,0.92\n", encoding="utf-8")
        (self.proj / "data" / "mock_test.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (self.proj / "plan").mkdir()
        (self.proj / "plan" / "long-range-thinking.md").write_text("# Thinking\nCore insight.\n", encoding="utf-8")
        (self.proj / "chapters").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_full_scan_no_120_truncation_and_bulk_grouping_and_audit_kb(self):
        # Create 130+ files including bulk figures dir (>15 pngs) and a late-alphabet doc
        fig_dir = self.proj / "bulk_figs"
        fig_dir.mkdir()
        for i in range(25):
            (fig_dir / f"fig_{i:02d}.png").write_bytes(b"PNG")
        docs_dir = self.proj / "a_docs"
        docs_dir.mkdir()
        for i in range(110):
            (docs_dir / f"doc_{i:03d}.md").write_text(f"# Doc {i}\n", encoding="utf-8")
        z_dir = self.proj / "z_notes"
        z_dir.mkdir()
        (z_dir / "实验复盘记录.md").write_text("# Notes\n", encoding="utf-8")

        r = run_py("rw.py", "init", str(self.proj), "--lang", "zh", "--genre", "thesis", "--profile", "light")
        self.assertEqual(r.returncode, 0, r.stderr)
        res = json.loads(r.stdout)
        self.assertGreater(res["scanned_files"], 135)
        self.assertEqual(res["bulk_grouped_dirs"], 1)

        kb_text = (self.proj / ".paper" / "kb-index.md").read_text(encoding="utf-8")
        self.assertIn("z_notes/实验复盘记录.md", kb_text)
        self.assertIn("bulk_figs/ [25 .png]", kb_text)

        # Audit should report 100% coverage right after init
        r_aud = run_py("rw.py", "audit-kb", str(self.proj), "--json")
        self.assertEqual(r_aud.returncode, 0, r_aud.stderr)
        aud = json.loads(r_aud.stdout)
        self.assertEqual(aud["coverage_pct"], 100.0)

        # Add a new unindexed doc & narrow kb_roots -> audit must catch both
        (z_dir / "新增资料.md").write_text("# New doc\n", encoding="utf-8")
        meta_p = self.proj / ".paper" / "meta.json"
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        meta["kb_roots"] = ["a_docs"]
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

        r_aud2 = run_py("rw.py", "audit-kb", str(self.proj), "--json")
        aud2 = json.loads(r_aud2.stdout)
        self.assertEqual(aud2["unindexed_high_signal_count"], 1)
        self.assertIn("z_notes", aud2["missing_kb_roots"])

    def test_rw_digest_stdlib_docx(self):
        docx_p = self.proj / "notes.docx"
        make_minimal_docx(docx_p, ["第一章 观测背景", "记录具有明显物理惯性。"], rows=[["指标", "数值"], ["样本", "1200"]])
        r = run_py("rw.py", "digest", str(docx_p))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("stdlib-docx-xml", r.stdout)
        self.assertIn("记录具有明显物理惯性", r.stdout)
        self.assertIn("| 样本 | 1200 |", r.stdout)

    def test_rw_snapshot_rolling_and_auto_diff(self):
        run_py("rw.py", "init", str(self.proj))
        ch1 = self.proj / "chapters" / "01-intro.md"
        ch1.write_text("测试集包含1200条记录，步长$r=[4,4,2,2]$[@ref01]。\n", encoding="utf-8")
        for _ in range(7):
            self.assertEqual(run_py("rw.py", "snapshot", str(ch1)).returncode, 0)
        snaps = list((self.proj / ".paper" / "snapshots").glob("*.md"))
        self.assertEqual(len(snaps), 5)

        # Safe edit preserving spans -> diff passes automatically against latest snapshot
        ch1.write_text("在包含1200条记录的测试集上，模型设置步长$r=[4,4,2,2]$[@ref01]。\n", encoding="utf-8")
        r_ok = run_py("rw.py", "diff", str(ch1))
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout)

        # Mutate number -> diff fails
        ch1.write_text("在包含1300条记录的测试集上，模型设置步长$r=[4,4,2,2]$[@ref01]。\n", encoding="utf-8")
        self.assertEqual(run_py("rw.py", "diff", str(ch1)).returncode, 1)

    def test_rw_check_light_and_strict_and_state_json(self):
        run_py("rw.py", "init", str(self.proj), "--lang", "zh", "--genre", "journal_conf", "--profile", "light")
        # Unconfirmed outline -> prepare BLOCKED
        self.assertEqual(run_py("rw.py", "check", str(self.proj), "--stage", "prepare").returncode, 1)

        meta_p = self.proj / ".paper" / "meta.json"
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        meta["outline_confirmed"] = True
        meta["no_figures"] = True
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

        (self.proj / "chapters" / "01-intro.md").write_text(
            "# 引言\n\n工业监测序列易受环境漂移干扰[@ref01]，本文提出周期解耦框架，步长$r=[4,4,2,2]$。\n",
            encoding="utf-8",
        )
        r_all = run_py("rw.py", "check", str(self.proj), "--stage", "all", "--profile", "light")
        self.assertEqual(r_all.returncode, 0, r_all.stdout)
        self.assertTrue((self.proj / ".paper" / "state.json").exists())

        st = json.loads(run_py("rw.py", "status", str(self.proj), "--json").stdout)
        self.assertEqual(st["overall"], "PASS")
        self.assertEqual(st["chapters"]["chapters/01-intro.md"]["stage"], "verified")

        # strict review blocks without four-pass-report & Capability-use audit
        r_sr = run_py("rw.py", "check", str(self.proj), "--stage", "review", "--profile", "strict")
        self.assertEqual(r_sr.returncode, 1)
        self.assertIn("four-pass-report", r_sr.stdout)

        # Add four-pass + Capability-use audit -> strict ALL PASS
        (self.proj / ".paper" / "four-pass-report.md").write_text("# Four-Pass\nPASS\n", encoding="utf-8")
        with (self.proj / ".paper" / "progress.md").open("a", encoding="utf-8") as fh:
            fh.write("\n### Capability-use audit\n- Profile: strict\n- Verified via rw.py check\n")
        r_sa = run_py("rw.py", "check", str(self.proj), "--stage", "all", "--profile", "strict")
        self.assertEqual(r_sa.returncode, 0, r_sa.stdout)

    def test_gate_compat_shim_works(self):
        run_py("rw.py", "init", str(self.proj), "--profile", "light")
        meta_p = self.proj / ".paper" / "meta.json"
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        meta["outline_confirmed"] = True
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        self.assertEqual(run_py("gate.py", "prepare", "--project", str(self.proj)).returncode, 0)


class TestConditionalHooksAndOtherTools(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_hook_silent_exit_without_paper_project(self):
        r = subprocess.run(
            ["bash", str(HOOKS / "run-hook.cmd"), "session-start"],
            capture_output=True,
            text=True,
            cwd=str(self.dir),
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.strip(), "")

    def test_hook_session_start_claude_and_cursor_json_schemas(self):
        proj = self.dir / "paper_proj"
        proj.mkdir()
        run_py("rw.py", "init", str(proj), "--title", "测试论文项目")

        # Claude Code env -> hookSpecificOutput.additionalContext
        env_claude = os.environ.copy()
        env_claude["CLAUDE_PLUGIN_ROOT"] = str(ROOT)
        env_claude.pop("CURSOR_PLUGIN_ROOT", None)
        rc = subprocess.run(
            ["bash", str(HOOKS / "run-hook.cmd"), "session-start"],
            capture_output=True,
            text=True,
            cwd=str(proj),
            env=env_claude,
        )
        self.assertEqual(rc.returncode, 0, rc.stderr)
        pc = json.loads(rc.stdout)
        self.assertIn("hookSpecificOutput", pc)
        self.assertIn("测试论文项目", pc["hookSpecificOutput"]["additionalContext"])

        # Cursor env -> additional_context
        env_cursor = os.environ.copy()
        env_cursor["CURSOR_PLUGIN_ROOT"] = str(ROOT)
        ru = subprocess.run(
            ["bash", str(HOOKS / "run-hook.cmd"), "session-start"],
            capture_output=True,
            text=True,
            cwd=str(proj),
            env=env_cursor,
        )
        self.assertEqual(ru.returncode, 0, ru.stderr)
        pu = json.loads(ru.stdout)
        self.assertIn("additional_context", pu)
        self.assertIn("测试论文项目", pu["additional_context"])

    def test_hook_post_edit_matches_draft_paths_and_ignores_paper_dir(self):
        proj = self.dir / "thesis_proj"
        proj.mkdir()
        run_py("rw.py", "init", str(proj))
        (proj / "chapters").mkdir()
        draft = proj / "chapters" / "01-intro.md"
        draft.write_text("本文采用 Transformer 模型处理数据。\n", encoding="utf-8")

        env_claude = os.environ.copy()
        env_claude["CLAUDE_PLUGIN_ROOT"] = str(ROOT)
        env_claude.pop("CURSOR_PLUGIN_ROOT", None)

        payload_draft = json.dumps({"tool_input": {"file_path": str(draft)}})
        r1 = subprocess.run(
            [sys.executable, str(HOOKS / "rw_hook.py"), "post-edit"],
            input=payload_draft,
            capture_output=True,
            text=True,
            cwd=str(proj),
            env=env_claude,
        )
        self.assertEqual(r1.returncode, 0, r1.stderr)
        p1 = json.loads(r1.stdout)
        self.assertIn("中英/中数夹空格", p1["hookSpecificOutput"]["additionalContext"])

        # Files inside .paper/ must be ignored silently
        payload_paper = json.dumps({"tool_input": {"file_path": str(proj / ".paper" / "core-facts.md")}})
        r2 = subprocess.run(
            [sys.executable, str(HOOKS / "rw_hook.py"), "post-edit"],
            input=payload_paper,
            capture_output=True,
            text=True,
            cwd=str(proj),
            env=env_claude,
        )
        self.assertEqual(r2.returncode, 0)
        self.assertEqual(r2.stdout.strip(), "")

        # Empty stdin must exit cleanly without crashing
        r3 = subprocess.run(
            [sys.executable, str(HOOKS / "rw_hook.py"), "post-edit"],
            input="",
            capture_output=True,
            text=True,
            cwd=str(proj),
            env=env_claude,
        )
        self.assertEqual(r3.returncode, 0)
        self.assertEqual(r3.stdout.strip(), "")

    def test_verify_literature_offline_and_coldread_and_ab(self):
        cand = self.dir / "candidates.json"
        cand.write_text(
            json.dumps({"references": [{"id": "vaswani2017", "title": "Attention Is All You Need", "first_author": "Vaswani", "doi": "10.48550/arXiv.1706.03762", "year": 2017, "url": "https://arxiv.org/abs/1706.03762"}]}),
            encoding="utf-8",
        )
        out_json = self.dir / "verified.json"
        r = run_py("verify_literature.py", str(cand), "--out", str(out_json), "--offline")
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(out_json.read_text(encoding="utf-8"))
        self.assertEqual(data["results"][0]["authenticity"]["status"], "offline_unverified")

        out_dir = self.dir / "ab_out"
        r_ab = run_py("run_ab.py", str(ROOT / "regression" / "cases"), "--out", str(out_dir))
        self.assertEqual(r_ab.returncode, 0, r_ab.stderr)
        mech = json.loads((out_dir / "mechanical.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(mech), 5)
        for name, item in mech.items():
            self.assertTrue(item["protected_diff"]["ok"], name)
            self.assertFalse(item["NEW"]["hard_fail"], name)


if __name__ == "__main__":
    unittest.main()
