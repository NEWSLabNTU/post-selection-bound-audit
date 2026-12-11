"""Build the blank row index from the local, non-protected design contracts."""

from hashlib import sha256
from pathlib import Path
import re


OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent
BASE = "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
DEV = "cl436_womd_reader_implementation/s12/stage/dev33/"
R3 = DEV + "governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md"
OLD = "cl436_womd_reader_implementation/exec/ROWTABLE_CL436.md"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def cells(line):
    return [item.strip() for item in re.split(r"(?<!\\)\|", line)[1:-1]]


def by_number(path, pattern):
    rows = [cells(line) for line in read(path).splitlines() if re.match(pattern, line)]
    return {int(row[0][:3]): row for row in rows}


def numbered(keys, start):
    return dict(enumerate(keys.split(), start))


STATS = {
    **numbered("CV", 6),
    **numbered("E H Hdel Hdelall Hcomb W random_swap boundary boundary_absolute H_over_E Hcomb_over_E top_5pct_H_share", 9),
    **numbered("E H Hdel W", 21),
    **numbered("R2 R2_above_09 R2 interaction_rms row_only_rmse col_only_rmse holdout_R2 holdout_R2", 26),
    **numbered("holdout_unavailable holdout_undefined", 35),
    **numbered("order_mean order_absolute_mean order_max", 51),
}
ANNOTATION = (
    "selected_rate main matched absolute absolute_matched distance distance_matched "
    "type_VEHICLE type_PEDESTRIAN type_CYCLIST history_1 history_2 history_3 permutation "
    "swap_endpoint_hit swap_hit_difference distance_endpoint_hit distance_endpoint_difference"
)
NOISE = "P_bar rho signed_gain worst_loss P_vs_H_spearman_replaceable aligned_max"
DIRECT = {
    5: "SA.census / JR.population.read_census",
    7: "JR.census.gates + R(007); SA.gate.{point,low,high,n,pass}",
    8: "JR.census.{gates,passing,n_passing,missing_pairs,archived_seeds,label}",
    34: "SA.counts.full_fit_undefined",
    104: "SA.grades_item8.in.signed",
    105: "SA.grades_item8.in.absolute",
    124: "SA.items_1_8.label_out_deletion_endpoint_hit",
    125: "SA.items_1_8.label_out_deletion_hit_difference",
    126: "SA.grades_item8.out.signed",
    127: "SA.grades_item8.out.absolute",
    128: "SA.counts + SA.census + 每个 SA.items_1_8.label_* 的 n",
    141: "JR.search.{reading,missing_bands,sentences}",
    149: "JR.step1a.targets[B].ordinary[Q_<source>]",
    150: "JR.step1a.targets[B].ordinary.T",
    151: "JR.step1a.targets[B].eps[0.1].S",
    152: "JR.step1a.targets[B].eps[ε].{Q'_source,Tprime}",
    153: "JR.step1a.targets[B].eps[ε].Sprime",
    154: "R(154) / JR.step1a_numeric_only",
    155: "R(155) / JR.step1a_numeric_only",
    156: "joint/INTEGRITY.json + JR.item10_integrity",
    157: "JR.retest 或 JR.interpretations_held",
    158: "R(158) / JR.three_seed_means",
    202: "JR.bias_direction.per_seed[seed].E.{mean,n}",
    203: "JR.bias_direction.per_seed[seed].T.{mean,n}",
    204: "JR.bias_direction.per_seed[seed].T_over_E",
    205: "JR.bias_direction.E_bar",
    206: "JR.bias_direction.T_bar",
    207: "JR.bias_direction.{reading,label,reason,cells}",
    208: "JR.bias_direction.ratio",
    230: "joint/THRESHOLDS.json → delta_W_mm",
    231: "joint/THRESHOLDS.json → m_mm, m_mm_provenance; INTEGRITY.threshold_triplets",
    267: "FC 第二预测表汇总行及逐实例 detail",
    268: "SA.counts.{windows,L0,L_ge_2,L_ge_32}",
    269: "R(269) / JR.population",
    270: "JR.disclosures",
    271: "FC P1′ 档案，查 list 与 id",
    272: "FC 第一预测表汇总行及分类行",
}
PAIR = {
    **numbered("T1-replaceable T1-all T2-correlation T2-exclusions", 54),
    **numbered("T3-mean T3-Hbar_dst T3-ratio T4-same T4-both_abstain T4-same_incl_abstain", 58),
    **numbered("T4-class T4-eq_m T4-distribution T4-gd_mean T4-Hdel_dst T4-gd_ratio T4-absdJ0-scene T4-absdJ0-wmean T4-absdJ0-median", 64),
    **numbered("T1-support T1-r_out T1-r_in T1-r_diff T2-grand T2-out T2-in T2-interaction T2-L1 T2-sum5 T2-total T2-acted T3-reconciliation", 73),
}
PROFILE = {}
for start, pred in ((179, "top1"), (185, "mix"), (191, "cv")):
    for time in range(3):
        for idx, stat in enumerate(("mean + A95_low/high", "median")):
            PROFILE[start + time * 2 + idx] = f"eval / {pred} / t{10 * (time + 1)} / {stat} + n"
PROFILE.update(numbered("train/{top1_e,mix_e,cv_e}/mean train/{top1_e,mix_e,cv_e}/median train/u/mean train/u/median train/u/hsm", 197))


def field(i):
    if i in DIRECT:
        return DIRECT[i]
    if i <= 4 or i in STATS:
        key = STATS.get(i)
        return f"R({i:03d})" + (f" / SA.items_1_8.{key}" if key else " / JR.receipts.controls")
    if 37 <= i <= 50:
        key = ("D U1 U32 Uall U1_minus_D U32_minus_U1 Uall_minus_U32").split()[(i - 37) % 7]
        kind = "raw" if i < 44 else "abstain"
        return f"SA.items_1_8.alignment_{kind}_{key}"
    if i in PAIR:
        return f"{'CL168' if i <= 72 else 'CL176'} 分表：{PAIR[i]}（索引描述，按 item/direction/stat 查键）"
    if 86 <= i <= 123:
        side, offset = ("in", i - 86) if i <= 103 else ("out", i - 106)
        return f"SA.items_1_8.label_{side}_{ANNOTATION.split()[offset]}"
    if 129 <= i <= 140:
        method = "N1" if i <= 134 else "N1b"
        return f"SA.noise.search[{method},δ].{NOISE.split()[(i - 129) % 6]}"
    if 142 <= i <= 148:
        key = "R H_vs_Hprime_spearman within_D_agreement D_agreement_exclusions same_winner_fraction native_error_change Hprime_over_H".split()[i - 142]
        return f"JR.n2[seed,ε].{key}"
    if 159 <= i <= 162:
        return "JR.item11[pair]." + "partial stratified undersized constant".split()[i - 159]
    if 163 <= i <= 178:
        return f"R({i:03d}); JR.12a[菜单,对照] / SA.item12.12a"
    if i in PROFILE:
        return f"PROFILE_AGGREGATES.csv → {PROFILE[i]}"
    if 209 <= i <= 223:
        return f"R({i:03d}); SA.arms.descriptive / JR.arms_pooled"
    if 224 <= i <= 229:
        return f"R({i:03d}); SA.arms.descriptive / JR.descriptive（旁列按 companion）"
    if 232 <= i <= 235:
        return f"R({i:03d}); JR.endpoints.{('W4', 'W2', 'W1', 'W3')[i - 232]}"
    if 236 <= i <= 266:
        return "FC 按 list、id 查 event / probabilities / outcome / detail"
    raise ValueError(f"Missing row mapping: {i}")


def role(i):
    if 61 <= i <= 72:
        return "历史后设对照"
    if 86 <= i <= 128:
        return "探索"
    if 154 <= i <= 155:
        return "可选数值"
    if 232 <= i <= 235:
        return ("登记主终点", "登记关键次要", "登记次要", "登记次要")[i - 232]
    if 236 <= i <= 267 or i >= 271:
        return "登记预测"
    if 54 <= i <= 60 or 73 <= i <= 85 or 129 <= i <= 157:
        return "登记控制"
    return "登记"


SECTIONS = (
    (1, 8, "人群和可用性门"),
    (9, 53, "原生误差、oracle、加性与顺序"),
    (54, 85, "普通种子对与迁移"),
    (86, 128, "注释探索"),
    (129, 158, "CL308 搜索、N2 和 Step 1a"),
    (159, 208, "条件稳定性、供体和偏差"),
    (209, 235, "校正、替换与终点"),
    (236, 272, "事先预测、汇总和披露"),
)


def table(rows):
    return "\n".join("| " + " | ".join(row) + " |" for row in rows)


def cite_row_text(cell, tag):
    parts = re.split(r"(?<=[.。;；!?！？])\s+", cell)
    return " ".join(
        f"{part[:-1]} [{tag}]{part[-1]}" if part in (
            "Keep longitudinal component only;", "Exactly N6 action set;"
        ) else f"{part} [{tag}]" if part else part
        for part in parts
    )


def claim(identifier, path):
    digest = sha256((ROOT / path).read_bytes()).hexdigest()
    return f"{identifier} | sha | {path} | {digest}"


def main():
    base = by_number(BASE, r"^\| \d{3} · ")
    old = by_number(OLD, r"^\| \d{3} \|")
    s1 = by_number(R3, r"^\| 28[0-6] · |^\| 27[3-9] · ")
    blocks = [
        "# CL436 逐量字段索引 r2",
        "Tier 1 - 字段映射错误会改变登记指标的解释，正式读取前可修订。\nAction: read-only",
        "本版取代 FIELD_INDEX_CL436.md，与主表和发布字段白名单 r2 联用。逐行保留规格号、管辖条款、计算定义和支持。结果栏使用空位 □。"
        "同一指标的方向、幅度、分层、比较角色和级别按规格拆行。025 在原表缺号。[C01][C02]",
        "SA = `seed/<seed>/SEED_AGGREGATES.json`，JR = joint/READINGS.json，"
        "R(n) = joint/RESULTS.csv 中按 row=n 并用 quantity、scope、level 区分的记录，"
        "FC = joint/FORECASTS.csv。CL168/176 均取 joint 写出的对应 pair 分表及 BANDS/RUN_CHECKS。"
        "各分表以 item、direction、stat 和支持数识别，索引中的描述缩写供人定位。"
        "旧执行行表的定位字段用于沿革，dev33 字段及其发布可用性由统筹按实际候选确认。"
        "[C02][C03][C04][C05]",
    ]
    for lo, hi, title in SECTIONS:
        rows = [("条款行 / 量", "管辖条款", "状态", "定义", "支持 / 带", "缺失或停止", "候选位置", "沿革定位", "结果"),
                ("---",) * 9]
        for i in range(lo, hi + 1):
            if i == 25:
                continue
            row = base[i]
            rows.append((row[0], row[1], role(i), cite_row_text(row[2], "C01"),
                         cite_row_text(f"{row[3]} / {row[5]}", "C01"),
                         cite_row_text(row[6], "C01"), field(i), cite_row_text(old[i][3], "C03"), "□"))
        blocks.extend(["## " + title, table(rows)])
    rows = [("条款行 / 量", "管辖条款", "定义", "候选字段", "缺失规则", "结果"), ("---",) * 6]
    for i in range(273, 287):
        rows.append((*(cite_row_text(cell, "C02") for cell in s1[i]), "□"))
    blocks.extend([
        "## S1 投影符号",
        "273–281 用 seed 的 PROJECTION_SIGN.json，282–284 用 joint 的同名文件。285–286 按 r3 的四份文件闭集。"
        "逐格带支持、遮蔽与失败原因。给站点汇集时仅使用许可输出。[C02]",
        table(rows),
        "\n".join((
            "```claims",
            claim("C01", BASE), claim("C02", R3), claim("C03", OLD),
            claim("C04", DEV + "womdr/joint_main.py"), claim("C05", DEV + "womdr/readings.py"),
            "```",
        )),
    ])
    with (OUT / "FIELD_INDEX_CL436_r2.md").open("x", encoding="utf-8", newline="\n") as output:
        output.write("\n\n".join(blocks) + "\n")


if __name__ == "__main__":
    main()
