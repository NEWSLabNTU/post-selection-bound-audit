"""Render the CL826 report and omit-one table from the retained raw readout."""

import csv
from pathlib import Path

import cl826_bound as B


RUN = Path(__file__).resolve().parent
T5 = RUN.parents[1]
TERM = RUN / "terminal_products"
SCORE = TERM / "241/score"


def fmt(value):
    return "NA" if value is None else f"{value:.9f}"


def interval(row):
    if row["usable"]:
        return f"{fmt(row['point'])} [{fmt(row['lower'])}, {fmt(row['upper'])}]"
    return f"{fmt(row['point'])} [无带，{row['reason']}]"


def load(path):
    return B.read_json(path)


def write_omit(metrics):
    out = RUN / "CL826_OMIT_ONE_POINTS.csv"
    with out.open("x", encoding="utf-8", newline="") as stream:
        names = ["metric", "omit_kind", "omitted", "valid_X_days", "valid_Y_days", "e_X_mm", "e_Y_mm", "e_mm"]
        writer = csv.DictWriter(stream, fieldnames=names)
        writer.writeheader()
        for which in ("J", "H", "Hdel"):
            for level, rows in metrics[which]["omit_one"].items():
                for row in rows:
                    x, y, _ = row["effective_days"]
                    writer.writerow(dict(metric=which, omit_kind=level, omitted=row["omitted"], valid_X_days=x,
                                         valid_Y_days=y, **{f"{key}_mm": value for key, value in row["points"].items()}))
    return out


def receipt(number, site):
    return T5 / f"cl131_post_seed2_tools/phase_b/ssh_log/{number:04d}_10.4.42.{site}"


def main():
    result = load(SCORE / "READOUT.json")
    collected = load(TERM / "originals_receipt.json")
    history = load(TERM / "243/capture/history.pass.json")
    uses = load(RUN / "records/score_launch_pins.json")
    launch = load(RUN / "records/score_launch_identity.json")
    transfer = load(RUN / "records/transfer_cl826_targets.meta.json")
    omits = write_omit(result["metrics"])
    report = []
    claim_rows = []

    def claim(path, category="sha"):
        path = Path(path)
        ref = f"C{len(claim_rows) + 1:02d}"
        claim_rows.append(f"{ref} | {category} | {path.relative_to(T5).as_posix()} | {B.digest(path)}")
        return f"[{ref}]"

    dispatch = claim(RUN.parent / "DISPATCH_CL826_PC_TRAIN_SCORING_r2.md")
    supplement = claim(RUN.parent / "SUPPLEMENT_01_CL826_P6_INPUT.md")
    design = claim(T5 / "cl799_cl417_positive_control/DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md")
    readout = claim(SCORE / "READOUT.json")
    product_hash = claim(SCORE / "OUTPUTS.json")
    preflight = claim(TERM / "241/records/p1.stdout.txt")
    synthetic = claim(TERM / "241/records/score_synthetic.stdout.txt")
    history_id = claim(TERM / "243/capture/history.pass.json")
    capture_id = claim(TERM / "243/capture/targets.pass.json")
    scope = claim(RUN / "records/scope_scan.stdout.txt")
    scope_items = claim(RUN / "records/scope_operations.json")
    prod_log = claim(TERM / "241/score_control/stdout.txt")
    start = claim(RUN / "records/score_launch_identity.json")
    capture_log = claim(TERM / "243/capture_control/stdout.txt")
    copy_record = claim(RUN / "records/transfer_cl826_targets.meta.json")
    export = claim(TERM / "originals_receipt.json")
    p6_res = claim(RUN / "records/p6/p6_results.json")
    p6_diff = claim(RUN / "records/p6/d5_fault_no_y_negation.diff")
    p6_plan = claim(RUN / "ACCEPTANCE_CL826_P6_SUPPLEMENT_01.md")
    p6_bind = claim(RUN / "records/p6_pre_run_pins.json")
    score_plan = claim(RUN / "ACCEPTANCE_CL826_SCORING_R2.md")
    score_bind = claim(RUN / "records/score_pre_run_pins_r2.json")
    cmd_bind = claim(RUN / "records/score_launch_pins.json")
    score_code = claim(RUN / "cl826_score_train_r2.py", "exec")
    source_code = claim(RUN / "cl826_capture_targets_r2.py", "exec")
    main_start = claim(receipt(launch["receipt"], "241") / "stdout.txt")
    start_terminal = claim(receipt(launch["terminal_receipt"], "241") / "stdout.txt")
    capture_terminal = claim(receipt(uses["capture_terminal_receipt"], "243") / "stdout.txt")
    collect_meta = claim(receipt(collected["241"]["receipt"], "241") / "meta.json")
    omitted = claim(omits)
    first_fail = claim(receipt(4934, "241") / "stdout.txt")
    lookup_diff = claim(RUN / "records/cl826_score_train_anchor_fix.diff")
    lookup_diff_source = claim(RUN / "records/cl826_capture_targets_anchor_fix.diff")
    source_close = claim(TERM / "243/capture_control/exit_code")
    score_close = claim(TERM / "241/score_control/exit_code")
    label_gate = claim(TERM / "243/capture/label_read_started.json")
    original_combo = claim(T5 / "cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/ledgers.pass.json")
    code_frozen = claim(T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py", "exec")
    stage243 = claim(TERM / "243/records/p2_synthetic.stdout.txt")

    checks = result["checks"]
    j = result["metrics"]["J"]
    jc = j["contrasts"]
    e = jc["e"]
    coverage = j["coverage"]
    report.extend([
        "# CL826 正对照训练评分交付",
        "",
        f"**结论 {result['status']}。** e(J) {interval(e)} mm。e_X(J) {fmt(jc['e_X']['point'])} mm，"
        f"e_Y(J) {fmt(jc['e_Y']['point'])} mm。共同有效车日 X {coverage['X']['valid_days']}，"
        f"Y {coverage['Y']['valid_days']}。{readout}{design}",
        "",
        "级别 2。训练正对照读数使用签字设计 r5 的判据。",
        "Action: run",
        "Written {{NOW}}",
        "",
        "## 1 判定、共同支撑和敏感性",
        "",
    ])
    if result["status"] == "PASS":
        report.append(f"J 带可用且下端严格为正，两个块的 J 点值也严格为正。{readout}{design}")
    else:
        reasons = []
        if not checks["band_usable"]:
            reasons.append("J 带不可用（" + e["reason"] + "）")
        elif not checks["band_lower_positive"]:
            reasons.append("J 带下端不大于零")
        for block in ("X", "Y"):
            if not checks[f"e_{block}_positive"]:
                reasons.append(f"{block} 块 J 点值缺失或不大于零（{fmt(jc[f'e_{block}']['point'])} mm）")
        report.append("本次未满足的签字判据为" + "、".join(reasons) + f"。按 r2 在判定处停下。{readout}{dispatch}{design}")
    report.extend(["", "| 指标 | e_X | e_Y | e | δ |", "| --- | --- | --- | --- | --- |"])
    for name in ("J", "H", "Hdel"):
        c = result["metrics"][name]["contrasts"]
        report.append(f"| {name} [mm] | {interval(c['e_X'])} | {interval(c['e_Y'])} | {interval(c['e'])} | {interval(c['delta'])} |")
    report.extend(["", f"各格为原始点值和带。H 与 Hdel 用于描述。三个指标的 c、c − δ 按签字 r5 记为 NA。{readout}{design}",
                   "", "| 指标 | 块 | 共同有效车日 | 录制 | 窗口 |", "| --- | --- | ---: | ---: | ---: |"])
    for name in ("J", "H", "Hdel"):
        for block in ("X", "Y"):
            count = result["metrics"][name]["coverage"][block]
            report.append(f"| {name} | {block} | {count['valid_days']} | {count['recordings']} | {count['windows']} |")
    report.extend([
        "", f"w_train = {fmt(result['w_train_mm'])} mm，Δ = {fmt(result['delta_mm'])} mm。"
        f"逐个去掉车号和日期的点值在 [敏感性表](CL826_OMIT_ONE_POINTS.csv)，逐项来自原 D5 输出。{omitted}{readout}",
        "",
        "## 2 验收与实际运行",
        "",
        f"- P6 原 D5 四例和故障版两例均对上。车日扰动按块内 UTF-8 排序位次计算，样本标准差为 1 mm。"
        f"正例通过，混合例在有可用正带时因 Y 块点值失败，故障移除 Y 取负后两例翻转。{p6_res}{p6_diff}{p6_plan}{p6_bind}{code_frozen}",
        f"- P1 M_X 左、M_Y 右，已核两臂检查点、原台账头、索引、cache 与动作清单。每臂处理 12,940 窗、"
        f"12,190,177 动作。调换台账头的反例被拒绝。{preflight}{original_combo}{prod_log}",
        f"- P2 243 在原 H5Truth 打开的同一路由句柄上验证摘要并对 {history['windows']:,} 窗做 {history['t1_cells']:,} 项 T1 逐位核对。"
        f"全量通过后从同一原句柄读取两项训练目标字段。两类替身反例在读取标签前被拒绝。{history_id}{label_gate}{capture_log}{capture_terminal}{stage243}{source_close}",
        f"- 训练目标从 243 到 241 的认证传输为 {transfer['target_zip_bytes']:,} 字节。241 的逐窗组号、整体和逐窗摘要核对通过后，以原 CL131 "
        f"的训练 DictTruth 适配这批窗口。两臂预测分片保留在 241 原位置。{capture_id}{copy_record}{source_code}{prod_log}",
        f"- P3–P5 每批 128 窗、8 个 CPU 进程调用原 CL131 全量评分函数。替身原始与分批的 CSV 字节和 SUMMARY 数值相同。"
        f"实际同臂抽取覆盖两个 12,940 窗台账，原 D5 生成三个指标的日表、带和 r5 判定。{synthetic}{score_code}{prod_log}{readout}",
        f"- 241 原评分进程 PID {launch['pid']}，启动回执 #{launch['receipt']}，终态回执 #{launch['terminal_receipt']}，退出码为 0。"
        f"本机台北终态采样 {launch['terminal_taipei']}。{start}{main_start}{start_terminal}{score_close}",
        "",
        "## 3 原件、运行前绑定与范围",
        "",
        f"- 原件导出核对 241 的 {collected['241']['files']} 件和 243 的 {collected['243']['files']} 件。两臂动作原件在 241，"
        f"逐窗表、日表、SUMMARY 和正式原始输出已随交付。本机 [原件索引](terminal_products/originals_receipt.json) 与"
        f" [评分摘要](terminal_products/241/score/OUTPUTS.json) 绑定完整地址、字节数及 SHA-256。{export}{product_hash}{collect_meta}",
    ])
    for entry in collected["241"]["actions"]:
        report.append(f"- 241 动作原件 {entry['path']}，{entry['bytes']:,} 字节。{export}")
    report.extend([
        f"- 运行前登记 [P6 验收计划](ACCEPTANCE_CL826_P6_SUPPLEMENT_01.md)、"
        f" [P1–P5 验收计划 r2](ACCEPTANCE_CL826_SCORING_R2.md) 及各自脚本摘要。{p6_plan}{p6_bind}{score_plan}{score_bind}{cmd_bind}",
        f"- 首轮本地编排的远端预检误读了 cache 锚点键名。保留 #4934 的原 traceback。新版比较原 cache 的 anchor_us 与登记的"
        f" actual_anchor_timestamp_us，并用新根完成身份核对和替身。{first_fail}{lookup_diff}{lookup_diff_source}{preflight}",
        f"- 243 写入任务私有的源与控制目录，241 写入本轮两份预检与正式评分目录。PC 写入 run_02 和原 SSH 包装器证据。"
        f"训练目标的原样交接文件留在两台服务器的任务私有目录。P2 源记录绑定实际打开的训练路由与 18 个源分片。{history_id}{capture_log}{scope}{scope_items}{copy_record}",
        "",
        "| 分类 | 原件 | 支撑陈述 |",
        "| --- | --- | --- |",
        f"| 前提 | r2、补充 01、签字 r5。{dispatch}{supplement}{design} | 第 1 节判据和第 2 节 P1–P6。 |",
        f"| 前提 | CL799 台账身份、241 P1 与首次启动证据。{original_combo}{preflight}{start}{main_start} | 第 2 节两臂顺序、覆盖与进程身份。 |",
        f"| 前提 | 同句柄 T1、源终态、目标交接与实际评分日志。{history_id}{capture_terminal}{capture_id}{copy_record}{prod_log} | 第 2 节来源、配对和覆盖。 |",
        f"| 前提 | 第一次正式读数、产物摘要及出数与退出回执。{readout}{product_hash}{start_terminal}{score_close} | 第 1 节所有数值和判定。 |",
        f"| 背景 | 首轮执行方预检失败和字段映射更正。{first_fail}{lookup_diff} | 第 3 节的执行偏差。 |",
        f"| 工具 | Codex 扫描、底单、评分执行脚本和源脚本。{scope}{scope_items}{score_code}{source_code} | 第 3 节范围和原始回执。 |",
        "",
        "[正式读数](terminal_products/241/score/READOUT.json) · [正式原始 stdout](terminal_products/241/score_control/stdout.txt) · "
        "[P6 原始结果](records/p6/p6_results.json) · [SHA-256 清单](SHA256SUMS.txt)",
        "",
        "```claims",
        *claim_rows,
        "N01 | nocode | this delivery's arithmetic values, observed process states and scoped transport disposition use the attached readouts",
        "```",
    ])
    target = RUN / "REPORT_CL826_TRAIN_POSITIVE_CONTROL.md"
    with target.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write("\n".join(report) + "\n")
    print("CL826_REPORT_DRAFT", target, B.digest(target))


if __name__ == "__main__":
    main()
