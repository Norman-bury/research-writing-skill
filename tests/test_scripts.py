#!/usr/bin/env python3
"""Comprehensive stdlib unittest suite for research-writing-skill scripts."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def run_py(script, *args, cwd=None):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=True,
        text=True,
        cwd=cwd or str(ROOT),
    )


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

    def test_bug1_math_vector_not_misflagged_as_citeorder(self):
        f = self.write(
            "math_vec.md",
            "模型在编码端设定多尺度下采样步长$r=[4,4,2,2]$与隐藏维度$d=128$，测试集准确率达92.4%。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "gbt7714_numeric")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)
        self.assertNotIn("[引文顺序断裂", r.stdout)

    def test_bug1_real_citeorder_break_still_caught(self):
        f = self.write("bad_cite.md", "已有方法对非平稳噪声适应性不足[3]，后续研究提出自适应滤波[1]。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "gbt7714_numeric")
        self.assertEqual(r.returncode, 1)
        self.assertIn("引文顺序断裂", r.stdout)

    def test_cite_range_expansion_valid(self):
        f = self.write("range_cite.md", "前人工作围绕周期建模展开[1-3]，并在近期扩展至多通道结构[4]。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "gbt7714_numeric")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_bug2_body_paragraph_starting_with_table_is_scanned(self):
        f = self.write(
            "table_body.md",
            "表6展示了本文模型与基线的对比结果。首先，本文方法召回率更高。其次，误报率下降。综上所述，本文方法具有重要意义。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("机械过渡词", r.stdout)
        self.assertIn("段末空洞拔高", r.stdout)

    def test_bug2_standalone_caption_still_skipped(self):
        f = self.write(
            "caption_only.md",
            "表 6 不同模型在测试集上的性能对比\n\n"
            "本文方法在四个指标上均优于基线模型。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_bug2_english_body_starting_with_figure_is_scanned(self):
        f = self.write(
            "en_fig_body.md",
            "Figure 3 shows the ablation results. It is worth noting that our method delves into a pivotal tapestry.\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "en", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("空壳强调句", r.stdout)
        self.assertIn("英文AI-tell聚簇", r.stdout)

    def test_bug3_w08_name_restates_function_zh(self):
        f = self.write("w08_zh.md", "特征提取模块用于提取特征，以提升后续分类器的泛化能力。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("名字复述功能", r.stdout)

    def test_bug3_w08_name_restates_function_en(self):
        f = self.write("w08_en.md", "The feature extraction module extracts feature representations from raw sequences.\n")
        r = run_py("thesis_scan.py", f, "--lang", "en", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("名字复述功能", r.stdout)

    def test_w09_paper_by_paper_enumeration_detected(self):
        f = self.write(
            "w09.md",
            "张明等[1]提出了线性滤波方案。李华等[2]设计了卷积检测网络。王强等[3]构建了多尺度注意机制。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("罗列无对比", r.stdout)

    def test_halfwidth_punctuation_hard_gate_zh(self):
        f = self.write("half.md", "该方法在训练阶段引入周期约束,并采用平滑正则化。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "light")
        self.assertEqual(r.returncode, 1)
        self.assertIn("中文夹半角标点", r.stdout)

    def test_apa7_skips_numeric_citeorder_and_flags_mixing(self):
        f_ok = self.write(
            "apa_ok.md",
            "Prior studies report consistent flexibility benefits (Miller & Chen, 2022; Patel et al., 2023).\n",
        )
        r_ok = run_py("thesis_scan.py", f_ok, "--lang", "en", "--citation-style", "apa7", "--profile", "strict")
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout)

        f_mix = self.write(
            "apa_mix.md",
            "Prior studies report flexibility benefits (Miller & Chen, 2022) and workload effects [4].\n",
        )
        r_mix = run_py("thesis_scan.py", f_mix, "--lang", "en", "--citation-style", "apa7", "--profile", "strict")
        self.assertEqual(r_mix.returncode, 1)
        self.assertIn("混用数字编号引文", r_mix.stdout)

    def test_profile_light_vs_strict_behavior(self):
        f = self.write(
            "profile_diff.md",
            "值得注意的是，本文在测试集上采用滑动窗口评估模型性能。\n",
        )
        r_light = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "light")
        self.assertEqual(r_light.returncode, 0, r_light.stdout)
        self.assertIn("空壳强调句·提示", r_light.stdout)

        r_strict = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r_strict.returncode, 1)
        self.assertIn("空壳强调句·硬闸", r_strict.stdout)

    def test_footnote_style_skips_numeric_citeorder(self):
        f = self.write("law_fn.md", "依据《民法典》第1165条，过错责任原则要求行为人主观上存在过错[4]。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "footnote", "--profile", "light")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_significance_with_inline_latex_p_value_not_flagged(self):
        f = self.write("sig_p.md", "回归系数为0.061（$p < 0.01$），方向与统计显著性保持不变。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--citation-style", "author_year", "--profile", "light")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)

    def test_cjkspace_hard_gate_catches_cjk_english_and_cjk_digit(self):
        f_en = self.write("sp_en.md", "本文采用 Transformer 模型提取局部周期特征。\n")
        r_en = run_py("thesis_scan.py", f_en, "--lang", "zh", "--profile", "light")
        self.assertEqual(r_en.returncode, 1)
        self.assertIn("中英/中数夹空格·硬闸", r_en.stdout)

        f_num = self.write("sp_num.md", "测试集包含 1200 条独立观测记录，召回率达 92.4%。\n")
        r_num = run_py("thesis_scan.py", f_num, "--lang", "zh", "--profile", "light")
        self.assertEqual(r_num.returncode, 1)
        self.assertIn("中英/中数夹空格·硬闸", r_num.stdout)

    def test_cjkspace_passes_clean_tight_zh_and_ignores_math_and_code(self):
        f_ok = self.write(
            "sp_ok.md",
            "本文采用Transformer模型在15 min尺度下测试1200条样本，隐藏维度为$d=128$，配置见`config.yaml`。\n",
        )
        r_ok = run_py("thesis_scan.py", f_ok, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout)
        self.assertIn("(clean)", r_ok.stdout)

    def test_medical_uppercase_P_value_recognized(self):
        f = self.write("med_p.md", "暴露组较对照组风险显著升高（OR=1.84，P=0.016）。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "light")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)

    def test_compound_tail_overstatement_caught(self):
        f = self.write("tail_compound.md", "该异常识别框架具有重要的理论与现实意义。\n")
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "strict")
        self.assertEqual(r.returncode, 1)
        self.assertIn("段末空洞拔高", r.stdout)

    def test_adjacent_citations_do_not_inflate_breath_length(self):
        f = self.write(
            "breath_cite.md",
            "已有研究系统探讨了降雨与气压扰动对台站观测背景的影响[@he2018][@zhao2019][@zhang2024][@zhao2024]。\n",
        )
        r = run_py("thesis_scan.py", f, "--lang", "zh", "--profile", "light")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("(clean)", r.stdout)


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
        lock = self.write("lock.txt", "# comment line\n\nHarmonicNet\nCWRU\n")
        old = self.write(
            "old.md",
            "Notably, HarmonicNet leverages $T=512$ and $r=[4,4,2,2]$ on CWRU, reaching 94.6\\% with \\citep{smith2023} ($p < 0.01$).\n",
        )
        new = self.write(
            "new.md",
            "On CWRU, HarmonicNet uses $T=512$ and $r=[4,4,2,2]$, achieving 94.6\\% ($p < 0.01$) \\citep{smith2023}.\n",
        )
        r = run_py("protected_diff.py", old, new, "--lock", lock)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_changed_number_or_latex_citation_fails(self):
        old = self.write("o2.md", "The F1-score reaches 94.6\\% under \\citep{smith2023}.\n")
        new = self.write("n2.md", "The F1-score reaches 94.8\\% under \\citep{smith2023}.\n")
        r = run_py("protected_diff.py", old, new)
        self.assertEqual(r.returncode, 1)
        self.assertIn("94.6", r.stdout)

    def test_changed_author_year_citation_fails(self):
        old = self.write("o3.md", "Findings align with prior surveys (Miller & Chen, 2022).\n")
        new = self.write("n3.md", "Findings align with prior surveys (Miller & Chen, 2023).\n")
        r = run_py("protected_diff.py", old, new)
        self.assertEqual(r.returncode, 1)

    def test_dropped_lock_term_fails(self):
        lock = self.write("lock2.txt", "HarmonicNet\n")
        old = self.write("o4.md", "HarmonicNet achieves stable recall across windows.\n")
        new = self.write("n4.md", "The network achieves stable recall across windows.\n")
        r = run_py("protected_diff.py", old, new, "--lock", lock)
        self.assertEqual(r.returncode, 1)
        self.assertIn("TERM:HarmonicNet", r.stdout)

    def test_english_word_after_number_not_misparsed_as_unit(self):
        old = self.write("o5.md", "实验在 3200 个样本与 10 个模型上完成验证，窗口跨度 5 天。\n")
        new = self.write("n5.md", "Evaluation covers 3200 samples across 10 models over 5 days.\n")
        r = run_py("protected_diff.py", old, new)
        self.assertEqual(r.returncode, 0, r.stdout)


class TestCiteNumber(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / ".paper").mkdir()
        (self.dir / ".paper" / "refs.json").write_text(
            json.dumps(
                {
                    "b_ref": "Li H. Second work[J]. J. Test, 2023, 10(2): 12-20.",
                    "a_ref": "Zhang M. First work[J]. J. Test, 2024, 11(1): 1-11.",
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_first_appearance_numbering_and_ieee_adjacent_formatting(self):
        draft = self.dir / "draft.md"
        draft.write_text("前人工作探讨了周期建模[@b_ref][@a_ref]，后续又扩展了应用[@b_ref]。\n", encoding="utf-8")
        out_md = self.dir / "numbered.md"
        out_bib = self.dir / "bib.md"
        r = run_py("cite_number.py", str(draft), "--style", "ieee", "--out", str(out_md), "--bib", str(out_bib))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("[1], [2]", out_md.read_text(encoding="utf-8"))
        self.assertIn("扩展了应用[1]", out_md.read_text(encoding="utf-8"))
        bib = out_bib.read_text(encoding="utf-8")
        self.assertTrue(bib.startswith("[1] Li H."))

    def test_check_masks_math_and_catches_unknown_key(self):
        ok_draft = self.dir / "ok.md"
        ok_draft.write_text("下采样步长 $r=[4,4,2,2]$，方法参见[@a_ref]。\n", encoding="utf-8")
        r_ok = run_py("cite_number.py", str(ok_draft), "--check")
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout)

        bad_draft = self.dir / "bad.md"
        bad_draft.write_text("方法参见[@ghost_key]。\n", encoding="utf-8")
        r_bad = run_py("cite_number.py", str(bad_draft), "--check")
        self.assertEqual(r_bad.returncode, 1)
        self.assertIn("ghost_key", r_bad.stdout)


class TestKbInitAndGate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.proj = Path(self.tmp.name) / "demo_thesis"
        self.proj.mkdir()
        (self.proj / "data").mkdir()
        (self.proj / "data" / "eval_summary.csv").write_text("metric,val\nf1,0.92\n", encoding="utf-8")
        (self.proj / "data" / "mock_test.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (self.proj / "chapters").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_kb_init_creates_cards_and_classifies_assets(self):
        r = run_py(
            "kb_init.py",
            str(self.proj),
            "--lang", "zh",
            "--genre", "thesis",
            "--discipline", "stem",
            "--profile", "light",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        for card in ("meta.json", "core-facts.md", "kb-index.md", "chapter-memory.md", "voice-profile.md"):
            self.assertTrue((self.proj / ".paper" / card).exists(), f"missing {card}")
        kb_text = (self.proj / ".paper" / "kb-index.md").read_text(encoding="utf-8")
        self.assertIn("data/eval_summary.csv", kb_text)
        self.assertIn("| T1 |", kb_text)
        self.assertIn("data/mock_test.csv", kb_text)
        self.assertIn("| T0 |", kb_text)

    def test_gate_light_vs_strict_lifecycle(self):
        run_py("kb_init.py", str(self.proj), "--lang", "zh", "--genre", "journal_conf", "--discipline", "stem", "--profile", "light")
        # outline_confirmed defaults to false -> prepare BLOCKED
        r_p0 = run_py("gate.py", "prepare", "--project", str(self.proj))
        self.assertEqual(r_p0.returncode, 1)
        self.assertIn("outline_confirmed=false", r_p0.stdout)

        # Confirm outline -> light prepare PASSES even if thinking-map deleted
        meta_p = self.proj / ".paper" / "meta.json"
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        meta["outline_confirmed"] = True
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        (self.proj / ".paper" / "thinking-map.md").unlink()

        r_p_light = run_py("gate.py", "prepare", "--project", str(self.proj), "--profile", "light")
        self.assertEqual(r_p_light.returncode, 0, r_p_light.stdout)

        # strict prepare BLOCKS without thinking-map.md
        r_p_strict = run_py("gate.py", "prepare", "--project", str(self.proj), "--profile", "strict")
        self.assertEqual(r_p_strict.returncode, 1)
        self.assertIn("thinking-map.md", r_p_strict.stdout)

        # Re-run light prepare so .paper/prepare_check.json reflects light PASS
        self.assertEqual(run_py("gate.py", "prepare", "--project", str(self.proj), "--profile", "light").returncode, 0)

        # Write a clean chapter -> light write & review PASS without task-packets/blueprints/four-pass
        (self.proj / "chapters" / "01-intro.md").write_text(
            "# 引言\n\n传感器监测序列在复杂环境下易受背景漂移干扰[@ref01]，本文提出周期解耦识别框架，步长 $r=[4,4,2,2]$。\n",
            encoding="utf-8",
        )
        r_w_light = run_py("gate.py", "write", "--project", str(self.proj), "--profile", "light")
        self.assertEqual(r_w_light.returncode, 0, r_w_light.stdout)

        r_r_light = run_py("gate.py", "review", "--project", str(self.proj), "--profile", "light")
        self.assertEqual(r_r_light.returncode, 0, r_r_light.stdout)

        r_status = run_py("gate.py", "status", "--project", str(self.proj))
        st = json.loads(r_status.stdout)
        self.assertEqual(st["overall"], "PASS")

        # strict write BLOCKS without task-packets and blueprints
        r_w_strict = run_py("gate.py", "write", "--project", str(self.proj), "--profile", "strict")
        self.assertEqual(r_w_strict.returncode, 1)
        self.assertIn("task-packets", r_w_strict.stdout)
        self.assertIn("blueprints", r_w_strict.stdout)

    def test_gate_strict_full_pass_lifecycle(self):
        run_py("kb_init.py", str(self.proj), "--lang", "zh", "--genre", "journal_conf", "--discipline", "stem", "--profile", "strict")
        meta_p = self.proj / ".paper" / "meta.json"
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        meta["outline_confirmed"] = True
        meta["no_figures"] = True
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

        (self.proj / ".paper" / "task-packets").mkdir()
        (self.proj / ".paper" / "task-packets" / "01-intro.md").write_text("## Task Packet\n- Scope: ch1\n", encoding="utf-8")
        (self.proj / ".paper" / "blueprints").mkdir()
        (self.proj / ".paper" / "blueprints" / "01-intro.md").write_text("### P1\n- Role: context\n", encoding="utf-8")
        (self.proj / "chapters" / "01-intro.md").write_text(
            "# 引言\n\n工业传感器监测序列易受周期性环境漂移影响[@ref01]，本文构建频域解耦框架以提升异常检测精度。\n",
            encoding="utf-8",
        )
        (self.proj / ".paper" / "four-pass-report.md").write_text("# Four-Pass Audit\nPASS\n", encoding="utf-8")

        self.assertEqual(run_py("gate.py", "prepare", "--project", str(self.proj)).returncode, 0)
        self.assertEqual(run_py("gate.py", "write", "--project", str(self.proj)).returncode, 0)
        # Untouched template progress.md must BLOCK strict review until Capability-use audit section is filled
        r_rev_unfilled = run_py("gate.py", "review", "--project", str(self.proj))
        self.assertEqual(r_rev_unfilled.returncode, 1)
        self.assertIn("Capability-use audit", r_rev_unfilled.stdout)

        # Fill real Capability-use audit section -> strict review PASSES
        with (self.proj / ".paper" / "progress.md").open("a", encoding="utf-8") as fh:
            fh.write("\n### Capability-use audit\n- Gate profile: strict\n- Verification: gate.py write PASS\n")
        self.assertEqual(run_py("gate.py", "review", "--project", str(self.proj)).returncode, 0)
        st = json.loads(run_py("gate.py", "status", "--project", str(self.proj)).stdout)
        self.assertEqual(st["overall"], "PASS")
        self.assertEqual(st["profile"], "strict")

    def test_make_deliver_passes_on_clean_project(self):
        run_py("kb_init.py", str(self.proj), "--lang", "en", "--genre", "journal_conf", "--discipline", "stem", "--profile", "light")
        meta_p = self.proj / ".paper" / "meta.json"
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        meta["outline_confirmed"] = True
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        (self.proj / "chapters" / "01-intro.md").write_text(
            "# Introduction\n\nRotating machinery vibration monitoring requires frequency-aware decomposition [@ref01].\n",
            encoding="utf-8",
        )
        r = subprocess.run(["make", "-C", str(ROOT), f"PROJECT={self.proj}", "deliver"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('"overall": "PASS"', r.stdout)

    def test_gate_catches_body_contamination_and_submission_placeholders(self):
        run_py("kb_init.py", str(self.proj), "--profile", "light")
        meta_p = self.proj / ".paper" / "meta.json"
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        meta["outline_confirmed"] = True
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

        (self.proj / "chapters" / "01-intro.md").write_text(
            "# 引言\n\n正文内容完整。\n\n### 人工复核项\n- 待核实\n",
            encoding="utf-8",
        )
        r_contam = run_py("gate.py", "write", "--project", str(self.proj))
        self.assertEqual(r_contam.returncode, 1)
        self.assertIn("正文污染", r_contam.stdout)

        (self.proj / "chapters" / "01-intro.md").write_text(
            "# 引言\n\n实验指标见后续章节 [待补伦理审批号]。\n",
            encoding="utf-8",
        )
        r_draft = run_py("gate.py", "write", "--project", str(self.proj))
        self.assertEqual(r_draft.returncode, 0, r_draft.stdout)
        r_sub = run_py("gate.py", "write", "--project", str(self.proj), "--submission")
        self.assertEqual(r_sub.returncode, 1)
        self.assertIn("占位符", r_sub.stdout)

    def test_kb_init_thesis_target_chars_and_placeholder_t0(self):
        (self.proj / "TARGET_PLACEHOLDER.md").write_text("placeholder\n", encoding="utf-8")
        r = run_py("kb_init.py", str(self.proj), "--genre", "thesis", "--force")
        self.assertEqual(r.returncode, 0, r.stderr)
        meta = json.loads((self.proj / ".paper" / "meta.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["target_chars"], 30000)
        kb = (self.proj / ".paper" / "kb-index.md").read_text(encoding="utf-8")
        self.assertIn("TARGET_PLACEHOLDER.md", kb)
        self.assertIn("| T0 |", kb)


class TestVerifyLiteratureOfflineAndOtherTools(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_verify_literature_offline_mode(self):
        cand = self.dir / "candidates.json"
        cand.write_text(
            json.dumps(
                {
                    "references": [
                        {
                            "id": "vaswani2017",
                            "title": "Attention Is All You Need",
                            "first_author": "Vaswani",
                            "doi": "10.48550/arXiv.1706.03762",
                            "year": 2017,
                            "url": "https://arxiv.org/abs/1706.03762",
                            "container_title": "NeurIPS",
                        },
                        {
                            "id": "badref",
                            "title": "Hi",
                            "first_author": "",
                            "doi": "",
                            "url": "",
                        },
                    ]
                }
            ),
            encoding="utf-8",
        )
        out_json = self.dir / "verified.json"
        out_md = self.dir / "verified.md"
        r = run_py("verify_literature.py", str(cand), "--out", str(out_json), "--markdown", str(out_md), "--offline")
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(out_json.read_text(encoding="utf-8"))
        self.assertEqual(data["summary"]["mode"], "offline")
        self.assertEqual(data["summary"]["total_references"], 2)
        self.assertEqual(data["results"][0]["authenticity"]["status"], "offline_unverified")
        self.assertTrue(data["results"][0]["reverification"]["required"])
        self.assertIn("MISSING_URL", data["results"][1]["authenticity"]["flags"])
        self.assertEqual(len(data["code_trace"]["api_calls"]), 0)

    def test_coldread_packet_excludes_body_table_sentences(self):
        ch = self.dir / "ch.md"
        ch.write_text(
            "图 1 系统架构总览\n\n"
            "表6展示了消融实验结果。本文方法在所有指标上表现稳健。\n",
            encoding="utf-8",
        )
        out_dir = self.dir / "coldread"
        r = run_py("coldread_packet.py", str(ch), "--out", str(out_dir))
        self.assertEqual(r.returncode, 0, r.stderr)
        caps = (out_dir / "captions.md").read_text(encoding="utf-8")
        self.assertIn("图 1 系统架构总览", caps)
        self.assertNotIn("表6展示了", caps)

    def test_run_ab_on_repo_regression_cases(self):
        out_dir = self.dir / "ab_out"
        r = run_py("run_ab.py", str(ROOT / "regression" / "cases"), "--out", str(out_dir))
        self.assertEqual(r.returncode, 0, r.stderr)
        mech = json.loads((out_dir / "mechanical.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(mech), 5)
        for name, item in mech.items():
            self.assertTrue(item["protected_diff"]["ok"], f"{name} protected_diff failed: {item['protected_diff']}")
            self.assertLessEqual(item["NEW"]["total_hits"], item["OLD"]["total_hits"], f"{name} NEW has more hits than OLD")
            self.assertFalse(item["NEW"]["hard_fail"], f"{name} NEW hard failed")

    def test_session_start_hook_valid_json(self):
        r = subprocess.run(["bash", str(ROOT / "hooks" / "session-start")], capture_output=True, text=True, cwd=str(ROOT))
        self.assertEqual(r.returncode, 0, r.stderr)
        payload = json.loads(r.stdout)
        self.assertIn("additional_context", payload)
        self.assertIn("kb-grounding", payload["additional_context"])
        self.assertIn("academic-deai", payload["additional_context"])


if __name__ == "__main__":
    unittest.main()
