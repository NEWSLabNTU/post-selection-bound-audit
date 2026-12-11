"""Render aggregate-only CL474 deliverables from completed server runs."""
import hashlib
import json
from pathlib import Path
import re
import statistics

ROOT = Path.cwd()
SEEDS = ("20261006", "20261007", "20261008")


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def average(values):
    if isinstance(values[0], dict):
        return {key: average([v[key] for v in values]) for key in values[0]}
    return statistics.mean(values) if all(v is not None for v in values) else None


def scalar(v):
    if v is None:
        return "—"
    if isinstance(v, int) or isinstance(v, float) and v.is_integer():
        return f"{int(v):,}"
    return f"{v:.6f}"


def table(lines, data, rows):
    lines.extend(["", "| 项目 | 20261006 | 20261007 | 20261008 | 三种子均值 |",
                  "| --- | ---: | ---: | ---: | ---: |"])
    for label, path in rows:
        vals = data
        for key in path.split("."):
            vals = [v[key] for v in vals]
        lines.append("| " + " | ".join([label] + [scalar(v) for v in vals]) + " |")


def resource(stage):
    content = (ROOT / (stage + ".time")).read_text()
    elapsed = re.search(r"Elapsed \(wall clock\) time.*?\): (.+)", content).group(1).strip()
    peak = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", content).group(1))
    return dict(elapsed=elapsed, peak_rss_kib=peak)


def main():
    data = {s: read("seed_" + s + ".json") for s in SEEDS}
    counts = read("preflight.json")
    access = [read("access_" + s + ".json") for s in SEEDS]
    assert len(set(v["truth_sha256"] for v in data.values())) == 1
    stages = ["counts", "degenerate", "dry", "real"]
    for stage in stages:
        assert (ROOT / (stage + ".rc")).read_text().strip() == "0"
    for s, result in data.items():
        assert counts[s]["index"] == counts[s]["observed"]
        for group in result["metrics"].values():
            assert group["replace"]["actions"] == counts[s]["index"][2]
            assert group["delete"]["actions"] == counts[s]["index"][1]
    assert all(a["rc"] == 0 for a in access)
    avg = average([v["metrics"] for v in data.values()])
    p = avg["min6"]["delete"]["sign"]["1"]["all"]["action"]["hit"]
    status = ("≥ 0.90" if p >= .9 else "0.75 ≤ p < 0.90" if p >= .75 else "p < 0.75")
    text = [f"按第 5 节，全窗口删除动作、六模式主定义、|D₆| > 1 mm 的按动作合并正负号一致率，三颗种子平均 p = {p:.6f}，落在 {status} 档。",
            "", "# CL474 开发集删除效应与误差方向投影", ""]
    if p >= .9:
        text += ["在 nuPlan、AutoBot 开发集上，按删除动作、六模式最小误差口径，删除效应的正负号由位移在本窗口误差方向上的投影给出。"]
    elif p >= .75:
        sign = avg["min6"]["delete"]["sign"]["1"]
        text += [f"同一口径下，最佳模式切换动作的一致率为 {sign['switch']['action']['hit']:.6f}，未切换动作为 {sign['stay']['action']['hit']:.6f}。"]
    else:
        text += ["该机制在六模式口径下明显变弱。论文中投影一节的范围限定为 Top-1。"]
    text += ["", "本分析是 nuPlan、AutoBot 开发集上的事后描述，置于主结果表之外。投影依赖真值，只解释已经发生的增益符号。一阶展开本身会带来相关性，E 项以其他窗口的方向作对照。Beyond Accuracy 的 WOMD、AV2 数据不在本次分析范围内。",
             "", "## 主口径的三颗种子", ""]
    main_groups = [data[s]["metrics"]["min6"]["delete"] for s in SEEDS] + [avg["min6"]["delete"]]
    table(text, main_groups, [("动作数，|D₆| > 1 mm", "sign.1.all.actions"), ("本窗方向一致率","sign.1.all.action.hit"),
                              ("全猜多数一方","sign.1.all.action.majority"),("供体方向一致率","sign.1.all.action.donor"),
                              ("全部删除动作合并 Spearman(D₆, g₆)","pooled"),
                              ("最佳模式切换部分一致率，|D₆| > 1 mm","sign.1.switch.action.hit"),
                              ("最佳模式未切换部分一致率，|D₆| > 1 mm","sign.1.stay.action.hit")])
    text += ["", "## 自检与执行", "", "三颗种子的窗口 ID 集合、替换范围及 Pearson、Spearman 的 NA 位置均与 CL240 逐窗一致。四位小数的均值、中位数、上下四分位数和有效窗口数均通过补充 01 的核对。"]
    text += ["", "| 种子 | 全部窗口 | 锚点窗口 | Pearson 最大绝对差 | Spearman 最大绝对差 | 替换数（实测 / 索引） | 删除数（实测 / 索引） |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for s in SEEDS:
        a = data[s]["anchor"]
        obs, idx = counts[s]["observed"], counts[s]["index"]
        text.append(f"| {s} | {a['all_windows']} | {a['eligible']} | {a['pearson']['max_abs_diff']:.3g} | {a['spearman']['max_abs_diff']:.3g} | {obs[2]:,} / {idx[2]:,} | {obs[1]:,} / {idx[1]:,} |")
    text += ["", "轨迹数组按（动作、模式、输出帧、通道）排列。每颗种子的首个排序分片均为 (1709, 6, 60, 5)。下表为逐分片核对范围。计算使用前 30 帧的 x、y。",
             "", "| 种子 | 第一维实测最小值 / 最大值 | 后三维全部实测取值 |", "| --- | ---: | --- |"]
    for s in SEEDS:
        shapes = counts[s]["shapes"]
        text.append(f"| {s} | {min(v[0] for v in shapes)} / {max(v[0] for v in shapes)} | {sorted(set(tuple(v[1:]) for v in shapes))} |")
    text += ["", "六个模式均复制为 Top-1 的合成输入中，逐动作数组的字节和全部聚合输出一致。干跑使用 CL240 的替身真值和已部署的 dryrun.stride，通过三颗种子的完整流程，真值门调用次数为零。随后正式运行对每颗种子分别调用一次 H5Truth，经 check_split 后逐窗取开发集真值；30 个评分帧全部有效，三颗种子的真值摘要一致。每颗种子先通过锚点，再计算其余各项。",
             "", "| 阶段 | 实际用时（分:秒或时:分:秒） | 峰值常驻内存（KiB） |", "| --- | ---: | ---: |"]
    costs = {stage: resource(stage) for stage in stages}
    for label, stage in zip(("动作计数与形状","退化检查","全流程干跑","正式运行（三颗合计）"), stages):
        text.append(f"| {label} | {costs[stage]['elapsed']} | {costs[stage]['peak_rss_kib']:,} |")
    text += ["", "## 供体复现", "",
             "按 Top-1 的 J₁(S0) 调用 CL240 donor_pools。在按 ID 排序的窗口序号 k 上，取 stream(种子序号, k) 的前 20 个有放回整数抽样。两个六模式投影和 Top-1 共用供体编号，每种方向均按供体自己的真值逐帧归一化。下列 SHA-256 对每个窗口的 20 个供体在全种子排序中的从零开始序号，按窗口、再按抽取顺序拼接为小端有符号 64 位整数后计算。CL240 正式输出未留存逐次编号，未比对。",
             "", "| 种子 | 供体窗口编号序列 SHA-256 |", "| --- | --- |"]
    for s in SEEDS:
        text.append(f"| {s} | `{data[s]['donor_sha256']}` |")
    text += ["", "## 统计口径", "",
             "A 使用窗口内 Pearson 和带平均秩的 Spearman。替换、全部删除均从全窗口起算，合法删除只纳入 L_w ≥ 1。动作不足三个及任一变量恒定的窗口从窗口相关分布排除；合并相关保留所有动作。C 的 m 为六个同编号模式相对基线的位移模长，先对 30 帧平均，再对六模式平均。C 的符号相关保留 D 恰为零的动作。",
             "", "B、D、E 的分母均按表列严格死区筛选。动作等权直接合并；窗口等权先计算窗内比例，只对分母非零的窗口求算术平均。多数基线取对应权重的正向比例与负向比例中的较大值。最佳动作以账本顺序取首个最大值；每个有动作的窗口计一票。E 先对每个动作的 20 次供体符号命中求平均。三种子均值均为三颗独立统计量的算术平均。破折号表示分母为零或相关未定义。",
             "", "六模式以每个动作 ADE 最小的模式计算增益。完全并列且包含概率最高模式时取该模式，其余并列取编号最小者。固定模式对照只改变投影位移，增益、基线方向与切换标记沿用六模式主定义。Top-1 的切换标记取概率最高模式的编号变化。误差为零的帧方向记零。",
             "", "在 241 上串行按种子处理，限制为单线程 CPU，设置 ionice -c2 -n7 与 nice -n 10。逐动作和逐窗口真值或误差仅在内存中处理。原派发的回归锚点及供体口径分别依补充 01、02 执行。最初的无真值舍入核查保留在 anchor_check.log 与 code/check_stored_anchor.py。"]
    corr_rows = []
    for corr in ("pearson", "spearman"):
        for key, title in [("median","中位数"),("mean","均值"),("q05","5% 分位"),("q25","25% 分位"),
                           ("q75","75% 分位"),("q95","95% 分位"),("n","可算窗口"),("excluded","排除窗口"),
                           ("too_few","动作不足三个"),("constant","任一方恒定（动作数 ≥ 3）")]:
            corr_rows.append((corr.capitalize() + " " + title, corr + "." + key))
    for method, label in [("min6","六模式主定义"),("fixed6","六模式固定基线模式对照"),("top1","Top-1")]:
        text.extend(["", "## " + label])
        for part, part_label in [("delete","全部窗口删除"),("legal_delete","L_w ≥ 1 窗口删除"),("replace","全部窗口替换")]:
            text.extend(["", "### " + part_label, "", "**A、C 与最佳动作、切换率**"])
            g = [data[s]["metrics"][method][part] for s in SEEDS] + [avg[method][part]]
            table(text, g, [("窗口","windows"),("动作","actions"),("合并 Spearman(D, g)","pooled"),
                            ("合并 Spearman(增益绝对值, m)","magnitude_motion"),("合并 Spearman(sign(D), m)","sign_motion"),
                            ("最佳动作一致率","top_agreement"),("最佳动作可算窗口","top_windows"),("模式切换率","switch_rate")] + corr_rows)
            for cut in ("0","1"):
                text.extend(["", f"**B、D、E　增益绝对值 > {cut} mm**"])
                sign_rows = []
                for category, cname in [("all","全部"),("switch","切换"),("stay","未切换")]:
                    prefix = "sign." + cut + "." + category + "."
                    for key, title in [("actions","动作数"),("windows","窗口数"),("action.hit","动作等权一致率"),
                                       ("window.hit","窗口等权一致率"),("action.majority","动作等权多数基线"),
                                       ("window.majority","窗口等权多数基线"),("action.donor","动作等权供体一致率"),
                                       ("window.donor","窗口等权供体一致率")]:
                        sign_rows.append((cname+" · "+title,prefix+key))
                table(text, g, sign_rows)
    (ROOT / "REPORT_CL474.md").write_text("\n".join(text)+"\n", encoding="utf-8")
    combined = dict(primary=dict(p=p, tier=status), seeds=data, seed_mean=avg, preflight=counts,
                    resource=costs, truth_access=access, donor_draw_reference_compared=False)
    (ROOT / "RESULTS_CL474.json").write_text(json.dumps(combined, indent=2,allow_nan=False)+"\n", encoding="utf-8")
    lines = ["", "## CL474　删除动作与六模式最小误差（开发集真值访问）", ""]
    for a in access:
        lines.append(f"- {a['start']} 至 {a['end']}，任务 CL474，种子 {a['seed']}。241 上运行 `{a['command']}`（该种子分支）。H5Truth('dev', …, 'scoring', unlock) 经 check_split 读取一次，每窗一次，种子分支返回码 {a['rc']}，整次任务返回码 0。")
    (ROOT / "DEV_TRUTH_ACCESS_CL474.md").write_text("\n".join(lines)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
