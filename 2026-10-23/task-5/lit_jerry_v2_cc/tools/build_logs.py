# -*- coding: utf-8 -*-
"""把各流的卡片、检索日志、未核实清单合并成交付文件，并从 verify_results.json 生成 VERIFY_LOG.md。
用法:  python -I build_logs.py <verify_results.json>
只用标准库。只写本目录（lit_jerry_v2_cc）下的文件。
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rd(*p):
    with io.open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def wr(name, text):
    with io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text.rstrip("\n") + "\n")


# ---------------------------------------------------------------- VERIFY_LOG
# 结论: OK = 抽查到的关键数字与书目和卡片一致; FIX = 发现需要更正之处; PART = 一部分核到、一部分没核到
NOTES = {
 "S1-01": ("FIX", "Table 2 的 316/799、5569/6653 在 HTML v4 字面命中；附录 B（finite population）与 Corollary B.1 命中。卡片的引文 “no assumptions on the machine-learning algorithm” 在摘要页和 HTML 里都没有命中，**该引文作废**，报告不用。“Science”的命中来自页面上的 ScienceCast 链接，不是期刊信息，期刊仍为 [记忆]。"),
 "S1-02": ("OK", "题目、作者、“power tuning”、引文命中。卡片写明正文无数值表，本次未另核。发表处仍未找到。"),
 "S1-04": ("PART", "§8 的四个数（>85%、>70%、约 25%、>80%）命中，上下文与卡片一致。arXiv comments 里没有 ICML，会议仍为 [记忆]。"),
 "S1-05": ("PART", "“300 个人工评分约等于经典方法 600 个”命中（上下文：StratPPI Heur.，2 倍）。卡片里“区间宽度缩减提高约 10 个百分点”的写法没有核。arXiv comments 里没有 NeurIPS，会议仍为 [记忆]。"),
 "S1-16": ("OK", "ACL 2020（comments）、Theorem 1、“negatively biased”、“biased under weak conditions”、n=20 时覆盖率降到 0.7、1,000,000 次蒙特卡洛，全部命中。卡片引文的逗号位置与原文略有出入（原文无逗号），报告引用时按原文。"),
 "S1-18": ("OK", "NeurIPS 2020 论文集页：题目、两位作者命中。"),
 "S2-01": ("PART", "题目、作者命中；正文 “we can never verify that an arm is the best arm” 一句命中，支持卡片的论述。“2n+1 次观测”没有命中（可能是公式排版），未核。AISTATS 2016 仍为 [记忆]。"),
 "S2-02": ("OK", "JMLR 18 (2018) 1–52、5×–30×、70× 命中。"),
 "S2-03": ("OK", "PMLR 28(3):1238–1246、题目、“doubly-logarithmic” 命中。"),
 "S2-05": ("OK", "COLT 2016（comments）、题目、“tight lower bound” 命中。Theorem 1 的公式未核。"),
 "S2-06": ("OK", "NIPS 2011 论文集页：题目、作者、“locally smooth” 命中。"),
 "S2-08": ("OK", "题目、作者、LIPO/AdaLIPO、引文 “covering the whole input space” 命中。Lemma 9、Proposition 5/6 的内容未逐条核。ICML 2017 仍为 [记忆]。"),
 "S2-09": ("OK", "arXiv 2604.24545 的 comments 写明 NeurIPS 2014；题目、作者命中。"),
 "S2-11": ("OK", "NeurIPS 2019（comments）；Table 1 的 21.28 与 21.37 命中。"),
 "S2-12": ("OK", "ICML 2021（comments）；Table 1 的 1130±80 s 对 3330±50 s 命中（1130 在页面里是粗体数学字符，首轮正则没匹配到，人工看上下文确认）；250 次查询命中。"),
 "S2-16": ("OK", "DOI 10.1039/d0sc06805e 命中；97.7%、87.9%（top-50000，评估 2.4%）、94.8%、51.6%、66.8%、94.9% 全部命中，上下文与卡片一致。期刊卷期仍未核。"),
 "S2-17": ("OK", "PVLDB 2020（journal ref）；“up to 30x”、“fail as much as 75% of the time”、importance sampling、“catastrophically fail” 命中。与 S1-19 是同一篇，已合并。"),
 "S2-18": ("PART", "摘要 14.3×–20.6× 命中；正文页眉写明 SIGMOD ’21（卡片原标 [记忆]，现已核实）；0.16%–0.76% 的帧被 oracle 处理命中；“precision over 0.9” 命中。“分数误差 <0.1”未核。"),
 "S3-01": ("OK", "NeurIPS 论文集页写明 Advances in Neural Information Processing Systems 37 (NeurIPS 2024) Main Conference Track——**初版标 [记忆] 的会议已由主代理核实**。正文：32 次消融、“Leave-one-out is an oracle for the top-k log-probability drop metric”、引文命中。与 S5-07 是同一篇，已合并。"),
 "S3-02": ("OK", "arXiv 与 PMLR 两个题目都命中（确实不同，见 UNVERIFIED）；PMLR 162:9525–9587；Spearman ρ=0.98 与 0.94、300,000 与 1,500,000 个模型命中。"),
 "S3-03": ("PART", "题目、PMLR 267:28878–28903、摘要 “up to 20%” 命中。卡片已说明 R² 数值未读到，本次也没有核。"),
 "S3-04": ("OK", "摘要：比边际归因方法高 20%、比 SPEX 少 10× 推理，命中（首轮正则因 LaTeX 写法没匹配，人工确认）；NeurIPS 2025 页面写 “Spotlight Poster”。"),
 "S3-05": ("OK", "NeurIPS 2024（comments）；Theorem 3.5、amplification、cancellation、adaptive greedy 命中；正文称枚举全部子集是指数复杂度。全文没有出现 “exhaustive” 或 “brute-force”，与卡片“未见与穷举最优对比”相容（卡片已说明附录 C 未读）。"),
 "S3-06": ("OK", "ICML 2024（comments）；摘要 “no better than random selection” 命中。正文仍未读。"),
 "S3-10": ("FIX", "JMLR 23(43):1–46、题目、作者命中。卡片的引文 “providing a factor of two improvement over the naive approach” 在 arXiv 摘要页没有命中，**该引文作废**。"),
 "S3-12": ("OK", "PMLR 151:8780–8802；表 1 平均值行的 0.458、0.411、0.178 命中。"),
 "S3-16": ("OK", "NeurIPS 2024 页面题目命中；“unbiased”、0.81 对 0.58、512 个 KernelSHAP 样本与 1M 样本真值命中。"),
 "S4-01": ("PART", "博客题目、引文、LayerNorm 一节命中。页面里出现的 “Feb-March 2022” 指作者在 Anthropic 做该项目的时间，**不是发帖年份**；发帖年份仍为 [记忆]。"),
 "S4-02": ("OK", "题目、作者、GradDrop、“two classes of failure modes”、attention saturation、cancellation、Welch t 检验、“Cost of verified recall” 命中。arXiv 摘要页没有 comments 字段，会议未列。卡片已说明定量结果只在图里，本次也没有读图。"),
 "S4-03": ("OK", "NeurIPS 2023 ATTRIB Workshop（comments）；R²=0.27、最佳拟合线斜率 0.531、引文命中。"),
 "S4-04": ("OK", "COLM 2024（comments）；“Pearson correlation … consistently high (above 0.8)”命中；精确 patching 回路 faithfulness 超过 0.8 而 EAP/EAP-IG 停在较低水平命中；m=5、51% 命中。"),
 "S4-05": ("FIX", "ICLR 2017（comments）。主代理把 ar5iv 上的表 1 整段取出按列重排，Taylor 列为：逐层 0.77（AlexNet/Flowers）、0.73（VGG-16/Birds）、0.81（AlexNet/Birds）、0.60（VGG-16/Flowers）、0.58（AlexNet/ImageNet）；跨全部层不归一化 0.37、0.14、0.37、0.02、0.11；加逐层 ℓ2 归一化 0.75、0.73、0.78、0.70、0.55。**卡片只列了前三个数据集，范围写窄了**。更正为：逐层 0.58–0.81，跨层未归一化 0.02–0.37，归一化后 0.55–0.78（与初版报告的三个区间一致）。"),
 "S4-07": ("OK", "PMLR 70:1885–1894；“the predicted and actual changes matched closely”、500 个训练点、Pearson R=0.86、SmoothHinge t=0.001 时 R=0.95 命中。初版标 [记忆] 的表述现在可以写成：只对一个测试点、影响最大的 500 个训练点做了 LOO 重训对比。"),
 "S4-12": ("PART", "题目、三位作者（Sundararajan、Taly、Yan）、引文 “20 and 300 steps” 命中。arXiv 摘要页没有 ICML，会议仍为 [记忆]。"),
 "S4-13": ("OK", "题目、作者、top-k 256 与 batch 512、one-hot 梯度、88% 与 57%、引文命中。会议未核。"),
 "S4-14": ("OK", "CVPR 2022（comments）、“more than 150%”、白盒 PGD、黑盒 PSO、粒子数 10、最大迭代 100、ADE/FDE 平均上升 167%/150% 命中。**初版标 [记忆] 的优化手段已由主代理核实**。与 S6-06 是同一篇，已合并。"),
 "S4-15": ("OK", "ICLR 2024（comments；卡片原标 [记忆]，现已核实）；4.33×、1.22×、引文命中。"),
 "S4-16": ("OK", "题目；56.94 / 62.47 / 80.08、232.5 s 命中。"),
 "S5-03": ("OK", "题目、12.1X（median）命中。会议仍未核。"),
 "S5-06": ("PART", "题目、作者、>300×、Pearson 0.94 与 0.88、R=0.97、85% recall、KV 缓存约 1.6×、“half of the FLOPs”、“ignoring … numerical error … lossless”与实际有小数值差命中。发表处在页面上没有找到，仍未核。"),
 "S5-10": ("PART", "题目、early fusion 命中。arXiv 摘要页没有 ICRA，会议仍为 [记忆]。"),
 "S5-11": ("OK", "题目、ECCV 2024（comments）命中。"),
 "S6-01": ("PART", "NeurIPS 2026 poster 页题目为 “Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting”，LOO 的表述命中。项目页：Spearman ρ∈[0.003, 0.033]、LOO top-1 与 Monte Carlo Shapley top-1 一致 49.4%（AV2）/48.9%（Waymo）、chance≈4%、按距离或注意力排序约 0.20、Δ_i 用 minADE6 定义，命中。数据卡：2,685,450 行与 5,573,080 行命中；卡片写的“跨模型 ρ 0.026”在数据卡里只匹配到一个数据值（−0.026645），**没有核到**，项目页写的是 ρ≈0.02。项目页全文没有出现 swap / replace 字样。**论文正文仍未读**（OpenReview 未打开）。"),
 "S6-02": ("OK", "题目、作者、81 帧、4016 个 query、引文命中。"),
 "S6-04": ("PART", "Table 2 的 82.50、66.67、68.33 与 180 秒预算命中。arXiv 摘要页没有 ECCV，会议仍为 [记忆]。"),
 "S6-10": ("OK", "CVPR 2020 poster（comments；卡片原据检索结果，现已核实）；引文命中。"),
 "S6-11": ("PART", "0.627、0.90、0.21 命中。arXiv 摘要页没有 IV 2022，会议未核。"),
 "S6-14": ("OK", "题目、作者、引文命中。"),
 "S6-S1": ("PART", "Zenodo 记录页：题目、946 scenes per seed、“Exhaustive subset analysis”、1.844 m、16,832 参数、Embargoed 命中。页面显示的 DOI 是 10.5281/zenodo.23266553；10.5281/zenodo.23266552 在页面上没有出现。记录描述全文没有出现 swap / replace 字样。全文、代码仍不可读。"),
 "S6-S2": ("OK", "题目、ApproShapley、“scenes with at most 24 agents, for compute reasons”（Table III 标题）、引文命中。"),
}

SAMPLE = "S1-18 S2-02 S2-03 S2-05 S2-06 S2-09 S2-11 S2-12 S3-03 S3-05 S3-06 S3-10 S3-12 S3-16 S4-01 S4-04 S4-07 S4-12 S4-13 S4-14 S4-15 S4-16 S5-03 S5-10 S5-11 S6-01 S6-02 S6-04 S6-10 S6-11 S6-14 S6-S1 S6-S2".split()
A_CARDS = "S1-01 S1-02 S1-04 S1-05 S1-16 S2-01 S2-08 S2-16 S2-17 S2-18 S3-01 S3-02 S3-03 S3-04 S3-05 S4-02 S4-03 S4-04 S4-05 S4-13 S5-06 S6-01 S6-S1".split()


def build_verify(results):
    L = []
    L.append("# VERIFY_LOG：主代理抽查核实记录\n")
    L.append("日期：2026-11-10。执行：主代理。\n")
    L.append("## 1. 做法\n")
    L.append("- 抽样：`tools\\sample_cards.py`。去重后共 99 张卡片（S1-19 并入 S2-17，S5-07 并入 S3-01，S6-06 并入 S4-14）；"
             "用 `random.Random(20261110).sample` 抽 ⌈99/3⌉ = 33 张，再并上全部 23 张 A 级卡片（S1–S6），合计 50 张。")
    L.append("- 抽中的 33 张：" + " ".join(SAMPLE) + "。")
    L.append("- 另加的 A 级 17 张：" + " ".join(x for x in A_CARDS if x not in SAMPLE) + "。")
    L.append("- 取页：`tools\\verify_fetch.py` 用 `urllib` 直接打开每张卡片所列页面（arXiv 摘要页、arXiv HTML 或 ar5iv 正文、出版方页面），"
             "去掉 HTML 标签后对卡片上的关键数字和书目做**正则字面匹配**，并由主代理看命中处的上下文。"
             "这与子代理的做法不同：子代理读的是 WebFetch 小模型的转述，这里匹配的是页面原文。")
    L.append("- 共取 92 个页面，全部 HTTP 200，没有触发重试。没有打开或保存任何 PDF。")
    L.append("- 局限：①字面命中只说明该字符串出现在页面上；凡是数字，主代理都看了上下文，下表“主代理判断”写的是看过上下文后的结论；"
             "②图里的数值读不到；③每张卡只核了表中列出的几项，没列的项仍是子代理的 [核实] 等级；"
             "④S7 的 13 张卡片由主代理自己做，A 级 3 张（S7-01、S7-02、S7-03）另开了正文做匹配，记录在 `cards\\S7.md` 各卡的“核实状态”里，不在下表。\n")
    L.append("## 2. 汇总\n")
    n = {"OK": 0, "PART": 0, "FIX": 0}
    for c in results:
        n[NOTES[c][0]] += 1
    L.append(f"- 50 张中：关键项与卡片一致 {n['OK']} 张；部分核到、部分仍未核 {n['PART']} 张；发现需要更正 {n['FIX']} 张。")
    L.append("- 需要更正的三处：")
    L.append("  1. **S4-05（Molchanov 2017）**：卡片把 Taylor 准则对 oracle 的逐层 Spearman 写成 0.73–0.81、跨层未归一化写成 0.14–0.37，只覆盖了五个网络/数据集组合中的三个。"
             "按表 1 全部五组：逐层 0.58–0.81，跨层未归一化 0.02–0.37，加逐层 ℓ2 归一化 0.55–0.78。报告与 `PAPER_CARDS.md` 采用更正后的数字。")
    L.append("  2. **S1-01（PPI）**的引文、**S3-10** 的引文在所开页面上没有命中，作废。")
    L.append("- 由 [记忆] 升为 [核实] 的书目：ContextCite = NeurIPS 2024（论文集页）；Everest（S2-18）= SIGMOD ’21（正文页眉）；"
             "Zhang & Nanda（S4-15）= ICLR 2024（arXiv comments）；PKL（S6-10）= CVPR 2020（arXiv comments）；Extreme bandits = NeurIPS 2014（arXiv comments）。")
    L.append("- 仍为 [记忆] 的会议/期刊：PPI=Science、Active Statistical Inference=ICML 2024、Stratified PPI=NeurIPS 2024、"
             "S2-01=AISTATS 2016、LIPO=ICML 2017、IG=ICML 2017、Wayformer=ICRA 2023、KING=ECCV 2022、S6-11=IV 2022、Nanda 博客的年份。这些都不影响报告结论。")
    L.append("- 对初版报告四个 [记忆] 点的核实结果：")
    L.append("  - ContextCite 的会议：NeurIPS 2024，主代理核实（论文集页）。")
    L.append("  - Koh & Liang 的表述：主代理核实正文——对一个测试点、影响最大的 500 个训练点逐个移除并重训，预测与实际变化 “matched closely”；非凸 CNN 上 Pearson R=0.86。")
    L.append("  - Zhang et al. CVPR 2022 的优化手段：主代理核实正文——白盒 PGD，黑盒 PSO（10 个粒子，最多 100 次迭代）。")
    L.append("  - TracIn 的具体形式：S4-10 **没有被抽中**，主代理没有复核；采用子代理的 [核实]（TracInCP 为各 checkpoint 上学习率加权的梯度内积之和，§3.3 式 1）。\n")
    L.append("## 3. 逐卡记录\n")
    L.append("| 卡片 | 抽中方式 | 打开的页面数 | 字面命中/检查项 | 未命中的检查项 | 结论 | 主代理判断 |")
    L.append("|---|---|---:|---:|---|---|---|")
    lab = {"OK": "一致", "PART": "部分核到", "FIX": "有更正"}
    for c, entries in results.items():
        hits = sum(ch["hit"] for e in entries for ch in e["checks"])
        tot = sum(len(e["checks"]) for e in entries)
        miss = "；".join(ch["label"] for e in entries for ch in e["checks"] if not ch["hit"]) or "—"
        how = ("抽样+A" if c in SAMPLE and c in A_CARDS else "抽样" if c in SAMPLE else "A 级")
        L.append(f"| {c} | {how} | {len(entries)} | {hits}/{tot} | {miss} | {lab[NOTES[c][0]]} | {NOTES[c][1]} |")
    L.append("")
    L.append("## 4. 打开的页面清单\n")
    L.append("| 卡片 | URL | HTTP | 页面文本字符数 |")
    L.append("|---|---|---|---:|")
    for c, entries in results.items():
        for e in entries:
            L.append(f"| {c} | {e['url']} | {e['status']} | {e['chars']:,} |")
    L.append("")
    L.append("## 5. 主代理另外核对的本地事实\n")
    L.append("- `..\\cl121_trainspeed_241\\REPORT_CL121.md` 第 88 行：`compute_mean_s` 0.1218、`samples_per_s_excl_first3` 848.7、torch 2.11.0+cu128；`PROMPT_CL121_trainspeed_241.md` 第 4、23 行：batch 128、4 个 worker。主代理亲自读过。")
    L.append("- `..\\readonly_consumer_binding_20261026\\originals\\project\\unitraj\\models\\autobot\\autobot.py` 第 280–290 行：`social_attn_fn` 把 agent 嵌入直接送入编码层，没有槽位位置编码；第 276 行的 `pos_encoder` 只在时间注意力里用。主代理亲自读过，与 S5 的判断一致。Wayformer 的源码主代理没有复核，采用 S5 的 [核实·源码]。")
    L.append("- 同目录 `unitraj\\train.py` 第 4 行：`torch.set_float32_matmul_precision('medium')`。主代理亲自读过。评估脚本是否带同一设置没有核对。")
    L.append("- 这份本机源码副本与服务器上实际使用的版本是否一致，没有核对。")
    L.append("")
    L.append("## 6. S7 的 A 级卡片（主代理自己做的）\n")
    L.append("- S7-01（arXiv 2408.09008）：摘要页全文读过；HTML v3 取回 82,974 字符，目录里 §3 的三类近似与 §4 的四种失效情形命中；数值表没有读。")
    L.append("- S7-02（arXiv 2601.20251）：摘要页全文读过；HTML 取回 98,332 字符，“finite-population” 6 处命中。")
    L.append("- S7-03（arXiv 2607.05046）：摘要页全文读过；HTML 取回 87,264 字符，“control variate” 14 处、“up to 30%” 一句命中。")
    L.append("")
    L.append("## 7. 措辞检查（PROMPT 第 7 节的“升级词”）\n")
    L.append("对主代理写的文件（`REPORT_LIT_JERRY_V2.md`、`cards\\S7.md`、`search_logs\\S7.md`、本文件、`UNVERIFIED.md` 第 0 节、`cost_table.py`）"
             "用正则 `一直|即可|意味着|就是|完整|复现|首次|证明` 查了一遍。")
    L.append("- 首轮命中 4 处，已改写 3 处（报告里的“就是 9,464 万次”“借用即可”，S7-03 的“就是一张矩阵”）。")
    L.append("- 保留 1 处：S7-05 的“摘要称作者给出了证明”，转述的是该文摘要里的 “We prove that …”，主代理读过摘要。")
    L.append("- 本节与 `tools\\build_logs.py` 里出现这些词，是因为要列出被检查的词本身。")
    L.append("- 子代理写的 `cards\\S1.md` … `S6.md` 里共命中 24 处，主代理逐处看过："
             "“证明”都是转述论文的定理或说明“未证明”；“完整”指完整数据/完整样本或流程齐全；"
             "“就是”“即可”出现在标了 [推断] 的句子里或对论文设定的直接描述里（如“本文就是无噪声设定”）；"
             "“复现”出自 PyTorch 文档关于可复现性的转述。没有发现超出证据的断言，原文未改。")
    return "\n".join(L)


# ---------------------------------------------------------------- PAPER_CARDS
def cut_card(text, start_pat, pointer):
    """把从 start_pat 开始到下一个同级标题之前的一张卡片替换成一行指针。"""
    m = re.search(start_pat, text, flags=re.M)
    assert m, start_pat
    level = re.match(r"#+", m.group(0)).group(0)
    nxt = re.search(r"^(%s|---|## )" % re.escape(level + " "), text[m.end():], flags=re.M)
    end = m.end() + nxt.start() if nxt else len(text)
    return text[:m.start()] + m.group(0).rstrip() + "\n" + pointer + "\n\n" + text[end:]


def build_cards():
    s = {k: rd("cards", k + ".md") for k in ("S1", "S2", "S3", "S4", "S5", "S6", "S7")}
    s["S1"] = cut_card(s["S1"], r"^## S1-19\s*$", "- **已并入 S2-17**（同一篇：Kang et al., Approximate Selection with Guarantees using Proxies）。S1 流只读了摘要，S2 流读了正文。")
    s["S5"] = cut_card(s["S5"], r"^### S5-07\s*$", "- **已并入 S3-01**（同一篇：ContextCite）。S5 流补充的一条实现事实：各次消融前向可以完全并行（附录 C.3），没有做缓存复用。会议已核实为 NeurIPS 2024。")
    s["S6"] = cut_card(s["S6"], r"^### S6-06 .*$", "- **已并入 S4-14**（同一篇：Zhang et al., CVPR 2022）。S6 流补充：PSO 的惯性权重 1.0、加速系数 0.5/0.3；每个数据集随机取 100 个场景；黑盒查询上限约 10×100 = 1000 次为 [推断]。")
    # 主代理核对后的就地更正
    old = "  - 逐层平均：AlexNet/Flowers-102 Taylor 0.77（OBD 0.64，权重范数 0.17）；VGG-16/Birds-200 Taylor 0.73（OBD 0.59，权重 0.27）；AlexNet/Birds-200 Taylor 0.81（OBD 0.54）。"
    assert old in s["S4"]
    s["S4"] = s["S4"].replace(old, old + "\n  - **【主代理更正，见 VERIFY_LOG】** 表 1 共五组，另两组的 Taylor 列为：VGG-16/Flowers-102 逐层 0.60、跨层 0.02、归一化 0.70；AlexNet/ImageNet 逐层 0.58、跨层 0.11、归一化 0.55。五组合计：逐层 0.58–0.81，跨层未归一化 0.02–0.37，加逐层 ℓ2 归一化 0.55–0.78。下文“同层 0.73–0.81、跨层未归一化 0.14–0.37”的写法只覆盖了三组。")
    head = []
    head.append("# PAPER_CARDS：合并去重后的全部卡片\n")
    head.append("日期：2026-11-10。由 `tools\\build_logs.py` 从 `cards\\S1.md` … `cards\\S7.md` 合并生成；各流原件保留在 `cards\\`。\n")
    head.append("## 说明\n")
    head.append("- 共 112 张卡片：S1 18 张、S2 18 张、S3 21 张、S4 16 张、S5 10 张、S6 16 张（13 张新卡 + 3 张补充卡）、S7 13 张。三处重复已合并：S1-19→S2-17，S5-07→S3-01，S6-06→S4-14（原位置留了指针）。另有不计入卡片数的简记：S1 的 C 级 5 条、S2 的背景条目 7 条。")
    head.append("- **核实等级有两层**：S1–S6 卡片里的 [核实] 是子代理通过 WebFetch 打开页面、由小模型转述后填写的；主代理另外按固定种子抽查了 50 张（含全部 A 级），用脚本对页面原文做字面匹配，结果在 `VERIFY_LOG.md`。没被抽中的卡片，数字只有子代理这一层核实。S7 卡片由主代理直接读页面原文。")
    head.append("- “对应到我们”一栏全部是 [推断]，不是论文的结论。")
    head.append("- A 级卡片共 26 张：S1-01、S1-02、S1-04、S1-05、S1-16；S2-01、S2-08、S2-16、S2-17、S2-18；S3-01、S3-02、S3-03、S3-04、S3-05；S4-02、S4-03、S4-04、S4-05、S4-13；S5-06；S6-01、S6-S1；S7-01、S7-02、S7-03。\n")
    head.append("## 主代理核对后的更正与作废（优先于下面各卡的原文）\n")
    head.append("| 卡片 | 原写法 | 更正 |")
    head.append("|---|---|---|")
    head.append("| S4-05 | Taylor 对 oracle 的 Spearman：同层 0.73–0.81，跨层未归一化 0.14–0.37 | 表 1 五组合计：逐层 0.58–0.81，跨层未归一化 0.02–0.37，加逐层 ℓ2 归一化 0.55–0.78（卡内已加注） |")
    head.append("| S1-01 | 引文 “no assumptions on the machine-learning algorithm” | 页面上没有命中，作废 |")
    head.append("| S3-10 | 引文 “providing a factor of two improvement over the naive approach” | arXiv 摘要页没有命中，作废 |")
    head.append("| S1-16 | 引文 “statistically biased, under weak conditions” | 原文为 “their estimator is biased under weak conditions”；“negatively biased”见摘要 |")
    head.append("| S2-18 | 会议 SIGMOD 2021 为 [记忆] | 正文页眉写明 SIGMOD ’21，已核实 |")
    head.append("| S3-01 / S5-07 | S5-07 把 NeurIPS 2024 标为 [记忆] | NeurIPS 论文集页已核实 |")
    head.append("| S4-01 | 博客年份 [记忆] 2023 | 页面里的 “Feb-March 2022” 是项目时间，不是发帖年份；年份仍未核 |")
    head.append("| S4-15 | ICLR 2024 为 [记忆] | arXiv comments 写明 ICLR 2024，已核实 |")
    head.append("| S6-01 | 跨模型 LOO 排名平均两两 Spearman ρ：AV2 0.026、Waymo 0.021（数据卡） | 主代理没有核到这两个数；项目页写的是 ρ≈0.02。报告只用“约 0.02” |")
    head.append("| S6-10 | CVPR 2020 据检索结果 | arXiv comments 写 “CVPR 2020 poster”，已核实 |")
    head.append("| S2-14、S4-13 | 引文超过 15 个英文词 | 报告不引用这两句 |")
    head.append("| S7-04 | S4 流把它记为 “NeurIPS 2026”，只读到摘要 | arXiv 号 2606.09899，主代理读了摘要并匹配了正文；会议未核 |")
    head.append("")
    parts = ["\n".join(head)]
    for k in ("S1", "S2", "S3", "S4", "S5", "S6", "S7"):
        body = s[k]
        # 各流文件的一级标题降一级，避免合并后出现多个 H1
        body = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", body, flags=re.M)
        parts.append("\n---\n\n" + body.strip() + "\n")
    return "\n".join(parts)


def build_search():
    L = ["# SEARCH_LOG：检索日志（合并）\n",
         "日期：2026-11-10。由 `tools\\build_logs.py` 合并 `search_logs\\S1.md` … `S7.md`。S1–S6 由各子代理记录，S7（滚雪球、抽查取页、本机只读搜索）由主代理记录。\n"]
    for k in ("S1", "S2", "S3", "S4", "S5", "S6", "S7"):
        body = rd("search_logs", k + ".md")
        body = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", body, flags=re.M)
        L.append("\n---\n\n" + body.strip() + "\n")
    return "\n".join(L)


MAIN_UNVERIFIED = """# UNVERIFIED：未能核实或书目信息矛盾的条目（合并）

日期：2026-11-10。第 0 节由主代理写；其后是各子代理的清单原文（标题降了一级）。

## 0. 主代理汇总：会影响结论或需要用户知道的条目

| # | 条目 | 问题 | 对报告的影响 |
|---|---|---|---|
| M1 | S6-01 Right Results, Wrong Reasons / Beyond Accuracy（NeurIPS 2026） | 论文正文没有读到（OpenReview 返回验证页，没有绕过）。两处题名不同。卡片数字来自项目页与数据卡。它是否报告逐场景 max、是否含替换动作、是否有置信区间，无法从正文确认；项目页全文没有 swap / replace 字样。 | 报告把它当作“删除分量上最接近的已有工作”。新意判断里凡涉及它的句子都限定为“项目页与数据卡所示”。建议用户自己打开 OpenReview 正文核对（第 9 节）。 |
| M2 | S6-S1 Model-aware neighbor selection … LOO sensitivity distillation（Zenodo 软件记录） | 文件禁运到 2027-10-09；只有记录描述。描述里有“每个种子 946 个场景的穷举子集分析”，内容不可读。DOI 在页面上是 …553，cl112 原卡写 …552。 | 作为风险项保留；不能判断它与路线 A 的重叠程度。 |
| M3 | S4-10 TracIn 的具体形式 | 没有被抽中，主代理没有复核；采用子代理的 [核实]。 | 只用于更正初版的一条旁证，不影响结论。 |
| M4 | 没有被抽中的 49 张卡片 | 数字只有子代理（WebFetch 小模型转述）一层核实。 | 报告正文引用的数字尽量取自被抽查的卡片；取自未抽查卡片的数字在报告里标了“未抽查”。 |
| M5 | 纯推理吞吐 | 本机只找到训练步吞吐（`..\\cl121_trainspeed_241\\REPORT_CL121.md` 第 88 行）。AutoBot 推理、Wayformer 训练与推理都没有实测。 | 算力表用 250 / 1000 / 4000 前向/秒三档【估计】。 |
| M6 | 逐窗 N_w 分布 | 没有登记（`..\\cl93_registration_fill\\SEVENA_REGISTRATION_v2_DRAFT.md` 第 3 行）；task-5 里没有找到更新的逐窗计数。 | 算力表按 N ∈ {20,30,40,60,80} 做敏感性，不是预测。 |
| M7 | 本机 UniTraj 源码副本与服务器版本是否一致；评估脚本是否带 `set_float32_matmul_precision('medium')`；`remove_outliers` 的取值 | 都没有核对。 | S5 的缓存比例与确定性建议以此为前提，均为【估计】或 [推断]。 |
| M8 | 会议/期刊为 [记忆] 的条目 | PPI=Science；Active Statistical Inference=ICML 2024；Stratified PPI=NeurIPS 2024；Cross-PPI=PNAS；S2-01=AISTATS 2016；LIPO=ICML 2017；IG=ICML 2017；Molchanov 2019=CVPR 2019；Bae et al.=NeurIPS 2022；Wayformer=ICRA 2023；AutoBots=ICLR 2022；KING=ECCV 2022；O'Kelly et al.=NeurIPS 2018；S6-11=IV 2022。PPI++、AutoEval Done Right、AttriBoT、S7-01/02/03 的发表处没有找到。 | 参考文献表里这些条目只写 arXiv，会议名后标 [记忆]。英文 related work 草稿引用它们时只写作者与年份。 |
| M9 | Datamodels 的题目 | arXiv v1 为 “Datamodels: Predicting Predictions from Training Data”，PMLR 为 “Datamodels: Understanding Predictions with Data and Data with Predictions”。两个页面主代理都打开过。 | 参考文献用 PMLR 题目，括注 arXiv 题目。 |
| M10 | S6-03 AdvSim 的 BO 碰撞率 | 子代理报告 Table 6 为 28.5%、Table 2/5/7 为 32.0%，原文内部不一致；主代理没有抽到这张卡。 | 报告不引用这个数字。 |
| M11 | S1-05 的“区间宽度缩减提高约 10 个百分点” | 子代理认为原文记号有歧义；主代理只核了 300 对 600。 | 报告只引用 300 对 600。 |
| M12 | S4-02 AtP* 的定量结果 | 只在图里，子代理和主代理都没有读图。 | 报告只引用它的失效模式与评测协议，不引用数字。 |
| M13 | “无结构的有限集合上找精确最大值必须评估全部元素” | 没有找到把它作为定理陈述的可核实出处（S2 流）。 | 报告把它写成 [推断]（对抗者论证），并引 S2-01 的原句作旁证。 |
| M14 | 没有打开原文的经典文献 | Horvitz & Thompson 1952、Neyman 1934、Särndal et al. 1992、Cochran 1977、Chen & Chen 2000、Cassel–Särndal–Wretman 1976、Wolpert & Macready 1997。 | 不进参考文献表；报告提到时标 [记忆]。 |
| M15 | 滚雪球的覆盖 | GCG 的前向引用只取到前 1,000 条；Everest 的前向引用接口返回 0 条；S6-01、S6-S1 没有 arXiv 号，没有滚雪球。 | “前向引用里没有见到轨迹预测方向的同类工作”这句话的范围相应受限。 |
"""


def build_unverified():
    L = [MAIN_UNVERIFIED]
    for k in ("S1", "S2", "S3", "S4", "S5", "S6"):
        body = rd("cards", k + "_unverified.md")
        body = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", body, flags=re.M)
        L.append("\n---\n\n" + body.strip() + "\n")
    return "\n".join(L)


def main():
    with io.open(sys.argv[1], encoding="utf-8") as f:
        results = json.load(f)
    assert len(results) == 50 and set(results) == set(NOTES), (len(results), set(results) ^ set(NOTES))
    wr("VERIFY_LOG.md", build_verify(results))
    wr("PAPER_CARDS.md", build_cards())
    wr("SEARCH_LOG.md", build_search())
    wr("UNVERIFIED.md", build_unverified())
    print("ok")


if __name__ == "__main__":
    main()
