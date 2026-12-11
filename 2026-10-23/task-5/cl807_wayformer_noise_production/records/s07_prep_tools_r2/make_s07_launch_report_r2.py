#!/usr/bin/env python3
"""Write the seed-07 production launch report (r2), in Chinese, from the run records.

r2 (supersedes r1): the two append-only run logs are cited by line-match claims, not by
SHA-256, so the claims stay true after later appends (r1 draft withdrawn on self-review
before any gate run). No other change.

Times, digests and counts come from the raw outputs; claim rows are self-checked.
Exclusive create. Reads progress reads 01 and 02.

Usage: python -I -B make_s07_launch_report_r2.py --t5 T5
"""
import argparse
import json
import re
import sys
from pathlib import Path

T5_TOOLS = ("cl788_wayformer_ledger_stage_b", "s07_s08_controls_20261207", "tools")


def progress(path):
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("CL807_S07_ACTUAL_PRODUCTION_PROGRESS "):
            return json.loads(line.split(" ", 1)[1])
    raise SystemExit(f"no progress line in {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t5", required=True)
    a = ap.parse_args()
    t5 = Path(a.t5)
    sys.path.insert(0, str(t5.joinpath(*T5_TOOLS)))
    from make_control_receipts_r2 import Claims, esc, hm, sha_file  # noqa: E402

    cl = t5 / "cl807_wayformer_noise_production"
    r = cl / "records"
    ctl = t5 / "cl788_wayformer_ledger_stage_b" / "s07_s08_controls_20261207"
    target = cl / "REPORT_CL807_S07_PRODUCTION_LAUNCH_20261207.md"
    if target.exists():
        raise SystemExit(f"refused: {target} exists")
    p1 = progress(r / "CL807_S07_PRODUCTION_PROGRESS_01_RAW.txt")
    p2 = progress(r / "CL807_S07_PRODUCTION_PROGRESS_02_RAW.txt")
    if not (p1["launcher_alive"] and p2["launcher_alive"]):
        raise SystemExit("launcher not alive in a read; this template covers the running case only")

    c = Claims(t5)
    SIG = c.sha(r / "OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt")
    ORDER = c.out(r / "OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt", "次序不变：08 链退出后，先跑 07 对照、08 对照、CL137 写回比较，再上 07 生产。")
    RUL = c.sha(r / "OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt")
    PLAN = c.sha(cl / "ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_LAUNCH_r1.md")
    CAND = c.sha(r / "s07_production_prep_r2" / "PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json")
    GATE = c.sha(cl / "GATE_CL807_S07_RELEASE_R2_20261207.md")
    APPR = c.sha(r / "s07_production_prep_r2" / "APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt")
    REL = c.sha(r / "s07_production_prep_r2" / "PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json")
    PREP = r / "PREPARE_S07_APPROVED_R2_OUTPUT.txt"
    A1 = c.out(PREP, esc("APPROVED_RELEASE PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json ") + "[0-9a-f]{64}" + esc(" changed ['approval_record', 'approval_record_sha256', 'status']"))
    A2P = c.out(PREP, r"^VALIDATE approved execute=True PASS$")
    A2F = c.out(PREP, r"^VALIDATE candidate execute=True REFUSED separate production approval is required$")
    A3 = c.out(PREP, r"^ADDED_SENTENCE_CHARS 83$")
    G1 = c.out(PREP, r"^PREPARE_APPROVED_RESULT PASS$")
    G1R = c.out(r / "PREPARE_S07_APPROVED_R2_RERUN_MUSTFAIL_OUTPUT.txt", r"^STOP output exists: APPROVAL_RECORD_CL807_S07_RELEASE_R2\.txt$")
    DER = r / "DERIVE_S07_PRODUCTION_START_R2_OUTPUT.txt"
    L1 = c.out(DER, r"^LEFTOVER_06_TOKENS \[\]$")
    L1B = c.out(DER, r"^BASH_N rc 0")
    L1R = c.out(DER, r"^DERIVE_START_RESULT PASS$")
    START = c.sha(r / "start_s07_production_r2_142.sh")
    DIFF = c.sha(r / "DIFF_START_S06_TO_S07_PRODUCTION.txt")
    UP = c.out(r / "CL807_S07_APPROVED_UPLOAD_RAW.txt", r"^rc=0$")
    LR = r / "CL807_S07_PRODUCTION_LAUNCH_RAW.txt"
    OKS = c.out(LR, r"^/tmp3/thsxw_wf/cl807/s07_production_prep_r2/[A-Za-z0-9_.]+: OK$", 6)
    PRE = c.out(LR, r"^CL807_S07_SUBMISSION_PREFLIGHT_PASS$")
    sub_line = [l for l in LR.read_text(encoding="utf-8").splitlines() if l.startswith("CL807_S07_PRODUCTION_SUBMITTED ")][0]
    sub = json.loads(sub_line.split(" ", 1)[1])
    SUB = c.out(LR, esc('CL807_S07_PRODUCTION_SUBMITTED {') + ".*" + esc('"at": "%s"' % sub["at"]))
    SUBD = c.out(LR, esc('"destination": "%s"' % sub["destination"]))
    SSH = c.out(LR, r"^\[ssh_log\] #2294 host=10\.2\.15\.142 rc=0$")
    R1 = r / "CL807_S07_PRODUCTION_PROGRESS_01_RAW.txt"
    R2 = r / "CL807_S07_PRODUCTION_PROGRESS_02_RAW.txt"
    b = p1["fixed_MTR_baseline"]
    R1B = c.out(R1, esc('"fixed_MTR_baseline": {"baseline": {"begin_offset": %d, "end_epoch": %d, "end_offset": %d, "median_batch_s": %r,'
                        % (b["baseline"]["begin_offset"], b["baseline"]["end_epoch"], b["baseline"]["end_offset"], b["baseline"]["median_batch_s"]))
                + ".*" + esc('"captured_at": "%s", "pid": %d,' % (b["captured_at"], b["pid"])))
    adm1 = p1["MTR_admissions"][0]["data"]
    R1A = c.out(R1, esc('"guard_exceeded": false,') + ".*" + esc('"ratio": %r,' % adm1["ratio"]) + ".*" + esc('"threshold": 1.1}'))
    R1S = c.out(R1, esc('"launcher_alive": true, "launcher_pid": %d,' % p1["launcher_pid"]) + ".*"
                + esc('"shares": [{"committed_windows": %d, "name": "%s",' % (p1["shares"][0]["committed_windows"], p1["shares"][0]["name"])))
    R1SSH = c.out(R1, r"^\[ssh_log\] #2295 host=10\.2\.15\.142 rc=0$")
    R2L = c.out(R2, esc('"launcher_alive": true, "launcher_pid": %d,' % p2["launcher_pid"]))
    R2F = c.out(R2, esc('"finished_shares": %d,' % p2["finished_shares"]) + ".*" + esc('"total_shares": %d}' % p2["total_shares"]))
    ssh2 = re.search(r"^\[ssh_log\] #(\d+) host=10\.2\.15\.142 rc=0$", R2.read_text(encoding="utf-8"), re.M).group(1)
    R2SSH = c.out(R2, r"^\[ssh_log\] #%s host=10\.2\.15\.142 rc=0$" % ssh2)
    adm2 = p2["MTR_admissions"]
    ratios2 = [x["data"]["ratio"] for x in adm2]
    exceeded2 = [x for x in adm2 if x["data"]["guard_exceeded"]]
    if exceeded2:
        raise SystemExit("an MTR admission exceeded its guard in read 02; this template does not cover it")
    R2A = c.out(R2, esc('"guard_exceeded": true'), 0)
    shares2 = p2["shares"]
    RUNLOG_CTL = c.out(ctl / "records" / "RUN_LOG.md", r"Launch 3 of 3 done; 07 production next.")
    S8REP = c.sha(cl / "REPORT_CL807_S08_GPU_SEGMENT_20261207.md")
    CL137 = c.sha(ctl / "REPORT_CL137WF_S07_WRITEBACK_20261207.md")
    CL137V = c.out(ctl / "cl137wf" / "records" / "run_01" / "run" / "CL137WF_RECEIPT.json", esc('"status":"outside_tolerance"'))
    RT7 = c.sha(ctl / "RECEIPT_T3_S07_20261207.md")
    RT8 = c.sha(ctl / "RECEIPT_T3_S08_20261207.md")
    RB7 = c.sha(ctl / "RECEIPT_CHANGED_BATCH_S07_20261207.md")
    RB8 = c.sha(ctl / "RECEIPT_CHANGED_BATCH_S08_20261207.md")
    L7 = c.out(ctl / "records" / "LAUNCH_S07_CONTROLS_A1_RAW.txt", r"^=== local end 2026-12-07 14:30:43$")
    L8 = c.out(ctl / "records" / "LAUNCH_S08_CONTROLS_A1_RAW.txt", r"^A1_VERDICT OK$")
    LC = c.out(ctl / "cl137wf" / "records" / "LAUNCH_CL137WF_A1_RAW.txt", r"^=== local end 2026-12-07 14:42:41$")
    RUNLOG = c.out(r / "RUN_LOG_S07_PRODUCTION_LAUNCH.md", r"SLIP 2: while extracting fields from this raw")
    NEXTR = c.out(r / "RUN_LOG_S07_PRODUCTION_LAUNCH.md", r"Next read not before 15:16:22.")
    SLIP = c.out(r / "RUN_LOG_S07_PRODUCTION_LAUNCH.md", r"SLIP 1: progress read 01 was sent at 14:46:09")
    SUPP3 = c.line(cl / "SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md", 37,
                   "A control that fails its own checks is handled under supplement 01 and does not hold 07 production")

    L = []
    w = L.append
    w("# CL807 种子 20261007 生产启动报告：签署放行 r2，三项对照之后上线（2026-12-07）")
    w("")
    w(f"Tier 2 - 若有错，07 生产会依据与签署候选不一致的放行单、失真的批准记录，或在对照之前启动；本报告只读回启动回执与进度的 launcher、MTR 准入、份额计数，不读窗口预测文件 {PLAN}")
    w("Action: none（报告 07 生产已按负责人签字启动；本文件不启动任何东西）")
    w("写于 {{NOW}}（台北时间），会话「CL462 接续」（执行方）。")
    w(f"依据：负责人 13:53 签字存档 {SIG}；候选 r2 {CAND}；审查（6）把关记录 {GATE}；负责人 11:03 裁定 {RUL}；启动验收计划 {PLAN}。")
    w("")
    w("## 1 结果")
    w("")
    w(f"- 07 生产于 {hm(sub['at'])} 提交，ssh 记录 #2294；六个文件摘要核对 OK，提交前检查通过 {OKS}{PRE}{SUB}{SSH}。")
    w(f"- 目的地 {sub['destination']} {SUBD}。")
    w(f"- 读数 01（#2295）：launcher 在跑（pid {p1['launcher_pid']}）；MTR 基线于 {hm(b['captured_at'])} 取定，MTR pid {b['pid']}，中位批时 {b['baseline']['median_batch_s']} 秒 {R1B}{R1S}{R1SSH}。")
    w(f"- 读数 01 的首个 MTR 准入比 {adm1['ratio']}，低于阈值 1.1，guard_exceeded 为 false，只记录 {R1A}。")
    s2 = "；".join(f"{x['name']} 已提交 {x['committed_windows']} 窗{'，已完成' if x['share_finished'] else ''}" for x in shares2)
    w(f"- 读数 02（#{ssh2}，{hm(p2['at'])}）：launcher 在跑（pid {p2['launcher_pid']}）；已完成份额 {p2['finished_shares']} / {p2['total_shares']} {R2L}{R2F}{R2SSH}。")
    w(f"- 读数 02 的份额：{s2} {R2F}。")
    if R2A:
        w(f"- 读数 02 共 {len(adm2)} 条 MTR 准入记录，比值 {', '.join(repr(x) for x in ratios2)}，没有一条 guard_exceeded 为 true {R2A}。")
    w("")
    w("## 2 次序")
    w("")
    w(f"负责人签字原话：“次序不变：08 链退出后，先跑 07 对照、08 对照、CL137 写回比较，再上 07 生产。” {ORDER}")
    w(f"- 08 链 14:08:43 退出，八份门回执全部通过 {S8REP}。")
    w(f"- 07 对照 14:25:08–14:30:43 {L7}；08 对照 14:31:53–14:34:18，准入 OK {L8}；CL137 写回比较 14:35:06–14:42:41 {LC}；每项都做了读回和核对 {RUNLOG_CTL}。")
    w(f"- 07 生产在 CL137 退出之后 {hm(sub['at'])} 提交，与上述次序一致（计划行 L3）{SUB}{PLAN}。")
    w("")
    w("## 3 计划行")
    w("")
    w("| 行 | 结果 | 依据 |")
    w("|---|---|---|")
    w(f"| A1 | 批准放行单与候选 r2 只在 approval_record、approval_record_sha256、status 三个键不同 | {A1}{REL}{CAND} |")
    w(f"| A2 | r2 入口的 validate_release 接受批准放行单（执行），拒绝候选（应失败情形如期拒绝） | {A2P}{A2F} |")
    w(f"| A3 | 批准记录逐字载入签字存档中的原话，含加写的一句（83 字符），点名候选、把关记录与 r2 包装 | {A3}{APPR}{SIG} |")
    w(f"| G1 重跑 | 输出已存在，按设计拒绝 | {G1}{G1R} |")
    w(f"| L1 | 启动脚本由 06 的脚本逐项计数替换而来，无 06 残留，bash -n 通过；差异文件已存 | {L1}{L1B}{L1R}{START}{DIFF} |")
    w(f"| G4 | 两个新文件一次上传到 r2 文件夹，rc 0 | {UP} |")
    w(f"| L2 | 六个摘要 OK，提交前检查通过（MIG、MTR 进程、目的地、无其他生产父进程） | {OKS}{PRE} |")
    w(f"| L3 | 08 链退出与三项对照之后才启动 | {L7}{LC}{SUB} |")
    w("")
    w("## 4 对照交付与 CL137 结果")
    w("")
    w(f"- 补充 01 第 1 节四份回执均过 v6 门：07 T3 {RT7}、08 T3 {RT8}、07 换批 {RB7}、08 换批 {RB8}。")
    w(f"- 第 2 节报告过 v6 门 {CL137}。")
    w(f"- CL137 写回比较的状态为 outside_tolerance：原位写回与压缩形式在大多数动作上超出容差，模型输出依赖智能体槽位顺序；按补充 01 第 2 节如实记录，主线仍为压缩 {CL137V}{CL137}。")
    w(f"- 该运行通过了自身全部核对，因此不属于“对照未过自身核对”的情形；无论哪种情形都不阻 07 生产 {SUPP3}。")
    w("")
    w("## 5 偏差与失误")
    w("")
    w(f"- 读数 01 在提交后约 1.4 分钟发出，而计划写的是约 5 分钟；只读，不影响运行；下一次读数据此顺延至 15 分钟之后 {SLIP}。")
    w(f"- 读数 01 取字段时一次把该行管道给了 python -m json.tool（head -0，无输出，未据其作任何判断），违反“不写内联检查”的规矩，已记入运行日志 {RUNLOG}。")
    w("")
    w("## 6 之后")
    w("")
    w(f"- 状态读数间隔不少于 15 分钟，用 read_s07_production_progress_142.sh {NEXTR}。")
    w(f"- 若 MTR 写出结束记录之前某份额以 75 退出，按负责人加写的一句与 11:03 第 4 条，用续跑文件续跑剩余份额，不另行请示；续跑文件只在停下时按 06 的格式生成 {APPR}{RUL}。")
    w("")
    prose = "\n".join(L)
    used = set(re.findall(r"\[(C\d+)\]", prose))
    rows = [x for x in c.rows if x.split(" | ", 1)[0] in used]
    w("```claims")
    L.extend(rows)
    w("```")
    if re.search(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", prose):
        raise SystemExit("a full 64-hex digest is in the prose")
    with open(target, "x", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L) + "\n")
    print(f"WROTE {target}")
    print(f"CLAIMS {len(rows)}")
    print(f"SHA256 {sha_file(target)}")


if __name__ == "__main__":
    main()
