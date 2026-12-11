#!/usr/bin/env python3
"""Write the seed-08 step 6 delivery report (r5), in Chinese, from the run records.

r5 supersedes r4 (draft 4 refused by the v6 gate, claims stage, kept filled as
records/REPORT_S08_STEP6_PREP_DRAFT04_GATE_REFUSED.md): the gate reads claim regexes without trailing spaces, so the
DERIVED count regex now ends in a word-character class and the MTR_READING literal has no trailing space; one
disclosure bullet on draft 4.
No other change.

r4 supersedes r3 (draft 3 refused by the v6 gate, SUPERSEDED stage, kept as
records/REPORT_S08_STEP6_PREP_DRAFT03_GATE_REFUSED.md): adds the SUPERSEDED-OK line for DIFF_S07R2_S08_PREP.txt, whose
newer name-sibling DIFF_S07R2_S08_PREP_COUNTS.txt is a line count made from it, and one disclosure bullet on drafts 1-3.
No other change.

r3 supersedes r2 (draft 2 withdrawn on self-review before any gate run, kept as
records/REPORT_S08_STEP6_PREP_DRAFT02_SELF_REVIEW_WITHDRAWN.md): "nothing outside the plan" now says the acceptance plan
(the MTR query and upload also went to 142); the R10 plan-event claim also matches the last share, so "20 shares" is
claimed; the 07 status line uses the newest progress read on disk. No other change.

r2 supersedes r1 (draft withdrawn on self-review before any gate run, kept as
records/REPORT_S08_STEP6_PREP_DRAFT01_SELF_REVIEW_WITHDRAWN.md): the R1 row names the six kept lines as docstrings,
comments and one error message, and the no-signal sentence cites the run log. No other change.

Owner ruling 93c75970: acceptance plan and digest first, then derivation, AST comparison, bindings and the unsigned
release; reviewer (6) gates once, then the owner signs. Times, digests and counts come from the raw outputs; every claim
row is self-checked (Claims from make_control_receipts_r2.py). The append-only run log is cited by line-match claims only.
Exclusive create.

Usage: python -I -B make_s08_prep_report_r5.py --t5 T5
"""
import argparse
import json
import re
import sys
from pathlib import Path

T5_TOOLS = ("cl788_wayformer_ledger_stage_b", "s07_s08_controls_20261207", "tools")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t5", required=True)
    a = ap.parse_args()
    t5 = Path(a.t5)
    sys.path.insert(0, str(t5.joinpath(*T5_TOOLS)))
    from make_control_receipts_r2 import Claims, esc, hm, sha_file  # noqa: E402

    cl = t5 / "cl807_wayformer_noise_production"
    r = cl / "records"
    p8 = r / "s08_production_prep_r1"
    p7 = r / "s07_production_prep_r2"
    target = cl / "REPORT_CL807_S08_STEP6_PREP_20261207.md"
    if target.exists():
        raise SystemExit(f"refused: {target} exists")

    c = Claims(t5)
    RUL8 = c.sha(r / "OWNER_RULINGS_S08_STEP6_20261207.txt")
    RUL7 = c.sha(r / "OWNER_RULINGS_S07_STEP6_20261207.txt")
    RUL1103 = c.sha(r / "OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt")
    APPR7 = c.sha(p7 / "PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json")
    PLAN = c.sha(cl / "ACCEPTANCE_PLAN_CL807_S08_PRODUCTION_PREP_r1.md")
    PDR = c.out(r / "PLAN_DIGEST_RECORD_S08_PREP_r1.txt", esc("recorded 2026-12-07 19:27:11 before the first run of any tool it names"))
    PCC = c.out(r / "PLAN_S08_PREP_r1_CLAIMS_CHECK.txt", r"^CLAIMS 45 DIFFERING 0$")
    LOG = r / "RUN_LOG_S08_PREP_r1.md"
    LTOOLS = c.out(LOG, esc("- tools, digests before first run: derive_s08_prep_code.py 8409c05d"))

    DER = r / "DERIVE_S08_PREP_OUTPUT.txt"
    D1 = c.out(DER, r"^DERIVED \w", 5)
    D2 = c.out(DER, r"^DERIVED_FILES 5 folder s08_production_prep_r1$")
    D3 = c.out(DER, r"^  KEPT_TEXT ", 6)
    D4 = c.out(DER, esc("DERIVED cl807_mig_memory_admission_v5.py a860b81a") + ".*" + esc("byte copy identical"))
    DT = c.out(LOG, esc("- 19:27:16 R1 derive rc 0"))
    RR = r / "DERIVE_S08_PREP_RERUN_MUSTFAIL_OUTPUT.txt"
    R2A = c.out(RR, r"^output folder exists: ")
    R2B = c.out(RR, r"^rc=1$")

    AST = r / "CHECK_S08_PREP_AST_OUTPUT.txt"
    A1 = c.out(AST, r"^AST_CASE \S+ OK ", 5)
    A2 = c.out(AST, r"^AST_CASE run_cl807_production_nas_r4\.py OK .*" + esc("'changes_inside_Production_class': []"))
    A3 = c.out(AST, r"^MANIFEST_CASE 07_vs_08_gate_root OK .*" + esc("'same': 31,"))
    A4 = c.out(AST, r"^GATE_SCRIPT_CASE run_cl807_s07\.py -> run_cl807_s08\.py OK ")
    A5 = c.out(AST, r"^AST_SELFTEST \S+ CAUGHT$", 6)
    A6 = c.out(AST, r"^AST_TOTAL 13 UNEXPECTED 0$")
    A7 = c.out(AST, r"^AST_RESULT PASS$")
    ASTSHA = c.sha(AST)

    MQ = r / "CL807_S08_MTR_IDENTITY_RAW.txt"
    M1 = c.out(MQ, r"^\[ssh_log\] #2319 host=10\.2\.15\.142 rc=0$")
    M2 = c.out(MQ, r"^CL807_S08_MTR_IDENTITY .*" + esc('"pid": 632320, "pid_start_ticks": "278703683"'))
    M3 = c.out(MQ, r"^CL807_S08_MTR_IDENTITY .*" + esc('"run_end_record": false'))
    M4 = c.out(MQ, r"^CL807_S08_MTR_IDENTITY .*" + esc('"run_id": "bb2dada56e5546769cbf5c08950e2de9"'))
    M5 = c.out(MQ, r"^CL807_S08_MTR_IDENTITY " + esc('{"at": "2026-12-07T19:27:41+08:00"'))

    BO = r / "BUILD_S08_PREP_MATERIALS_OUTPUT.txt"
    B1 = c.out(BO, r"^BUILD_RESULT PASS$")
    B2 = c.out(BO, esc("NAS_BINDING_CHANGED_KEYS ['copy_receipt_path', 'seed']"))
    B3 = c.out(BO, esc("MTR_READING 2026-12-07T19:27:41+08:00 same_process_and_run_as_s07_binding True run_end_record False"))
    B4 = c.out(BO, esc("MTR_BINDING_CHANGED_KEYS_VS_S07 ['at', 'baseline', 'baseline_age_s', 'baseline_policy', 'cl807_seed']"))
    B5 = c.out(BO, esc("RELEASE_CHANGED_KEYS_VS_S07_SIGNED_R2 ['approval_record', 'approval_record_sha256', 'destination', "
                       "'entry_sha256', 'nas_input', 'run_name', 'seed', 'source_manifest_sha256', 'source_wave_sha256', "
                       "'statements', 'status', 'training_control']"))
    B6 = c.out(BO, esc("RELEASE PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json ") + "[0-9a-f]{64}"
               + esc(" status DRAFT_NOT_RELEASED shares 20 statements 8"))
    REL = p8 / "PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json"
    RELS = c.sha(REL)
    rel_sha = sha_file(REL)[:8]
    RL1 = c.out(REL, esc('"status": "DRAFT_NOT_RELEASED"'))
    RL2 = c.out(REL, esc('"approval_record": null,'))
    RL3 = c.out(REL, esc("The owner is asked to state at signing whether it extends to seed 08"))
    RL4 = c.out(REL, esc("Seed 08 does not start positive production before all three exist, so there is no change of order to record."))
    RL5 = c.out(REL, esc("Order: seed 08 production takes the MIG only after seed 07 production (production_s20261007_r1"))
    RL6 = c.out(REL, esc("If the record already exists when seed 08's parent starts, the parent writes it into MTR_BASELINE.json"))
    PREPS = c.sha(p8 / "PREP_SHA256.txt")
    prep_sha = sha_file(p8 / "PREP_SHA256.txt")[:8]
    MTRB = c.sha(p8 / "MTR_WATCH_BINDING_S08_RECORD_r1.json")
    NASB = c.sha(p8 / "NAS_INPUT_BINDING_S08_r1.json")

    TO = r / "TEMPLATE_CHECK_S08_OUTPUT.txt"
    T1 = c.out(TO, r"^TEMPLATE_CASE candidate_template_check OK exit 0 ")
    T2 = c.out(TO, r"^TEMPLATE_MUSTFAIL \S+ CAUGHT ", 7)
    T3 = c.out(TO, r"^TEMPLATE_TOTAL 8 UNEXPECTED 0$")
    SO = r / "TEST_S08_MTR_END_R1_OUTPUT.txt"
    S1 = c.out(SO, r"^PASS T", 9)
    S2 = c.out(SO, r"^SUMMARY 9/9$")
    S07 = c.out(r / "TEST_S07_MTR_END_R2B_OUTPUT.txt", r"^SUMMARY 9/9$")

    DIFF = c.sha(r / "DIFF_S07R2_S08_PREP.txt")
    CNT = r / "DIFF_S07R2_S08_PREP_COUNTS.txt"
    CN = c.sha(CNT)
    CN1 = c.out(CNT, r"^1 run_cl807_production_nas_r4\.py 16 changed$")
    CN2 = c.out(CNT, r"^3 cl807_mtr_record_r4\.py 8 changed$")
    CN3 = c.out(CNT, r"^5 cl807_mig_memory_admission_v5\.py 0 IDENTICAL$")
    CN4 = c.out(CNT, r"^11 run_cl807_s07\.py 6 changed$")
    HELP = c.out(LOG, esc("- helper s08_prep_tools/count_diff_lines_s08.sh 08789f88"))

    DF = c.out(r / "CL807_S08_PREP_PREUPLOAD_DF_RAW.txt", r"^ +[0-9]+ +[0-9]+ +2507086200 ")
    UP = r / "CL807_S08_PREP_UPLOAD_RAW.txt"
    U1 = c.out(UP, r"^sftp> mkdir /tmp3/thsxw_wf/cl807/s08_production_prep_r1$")
    U2 = c.out(UP, r"^sftp> put ", 10)
    U3 = c.out(UP, r"^rc=0$")

    PC = r / "CL807_S08_PREP_PLAN_CHECK_RAW.txt"
    P1 = c.out(PC, r": OK$", 12)
    P2 = c.out(PC, r"^=== production absent before: yes$")
    P3 = c.out(PC, r"^=== production absent after: yes$")
    P4 = c.out(PC, r"^CL807_PRODUCTION_PLAN .*" + esc('"protected_training_admission": "NOT_RETRIED", "seed": 20261008, "shares": [["N1", 0, "R"], ')
               + ".*" + esc('["N2", 1, "S"]], "windows": 2915}'))
    P5 = c.out(PC, esc('CL807_S08_NAS_NON_FORWARD_PLAN_PASS {"actual_read_paths": 6, "local_history_reads": 0, "NAS_writes": 0, '
                       '"writes_outside_plan_check_env": 0, "production_submitted": false, "admission_retried": false}'))
    P6 = c.out(PC, r"^CL807_S08_PLAN_WRITES_INSIDE_ENV \[\]$")
    lines = PC.read_text(encoding="utf-8").splitlines()
    k = [i for i, x in enumerate(lines, 1) if x.startswith("=== changed after marker")]
    if len(k) != 1:
        raise SystemExit("changed-after-marker line not found once")
    P7 = c.line(PC, k[0] + 1, "=== plan_check_env")
    P8 = c.out(PC, r"^\[ssh_log\] #2320 host=10\.2\.15\.142 rc=0$")
    PT = c.out(LOG, esc("- 19:30:09-19:31:01 R10 plan check #2320 rc 0"))
    NOSEND = c.out(LOG, esc("Nothing else sent to 142."))
    DR1 = c.out(LOG, esc("- 19:33:22 report draft 1 (r1 generator, sha 4f94af18) withdrawn on self-review"))
    DR2 = c.out(LOG, esc("- report draft 2 (r2 generator, sha ef4a425b) withdrawn on self-review"))
    DR3 = c.out(LOG, esc("- 19:35 report draft 3 (r3 generator, sha 7deb60e2) refused by the v6 gate, SUPERSEDED stage"))
    SLIPT = c.out(LOG, esc('- SLIP (correction to the line beginning "19:33:22 report draft 1"): that time was typed, not read.'))
    DR4 = c.out(LOG, esc("- report draft 4 (r4 generator, sha before fill 4ead5f33) refused by the v6 gate, claims stage, 2 flags"))
    RCPT1 = c.sha(cl / "CLAIMS_REPORT_CL807_S08_STEP6_PREP_20261207.txt")

    PR = sorted(r.glob("CL807_S07_PRODUCTION_PROGRESS_[0-9][0-9]_RAW.txt"))[-1]
    prog = [x for x in PR.read_text(encoding="utf-8").splitlines() if x.startswith("CL807_S07_ACTUAL_PRODUCTION_PROGRESS ")]
    if len(prog) != 1:
        raise SystemExit(f"progress line count in {PR.name}: {len(prog)}")
    pg = json.loads(prog[0].split(" ", 1)[1])
    if not pg["launcher_alive"]:
        raise SystemExit("launcher not alive in the newest read; this template covers the running case only")
    W1 = c.out(PR, esc('"finished_shares": %d,' % pg["finished_shares"]) + ".*" + esc('"total_shares": %d}' % pg["total_shares"]))
    W2 = c.out(PR, esc('"launcher_alive": true,'))
    W3 = c.out(PR, esc('"at": "%s"' % pg["at"]))

    L = []
    w = L.append
    w("# CL807 种子 20261008 第 6 步交付：以已签 07 r2 为底的生产候选、AST 比对、绑定与未签放行单（2026-12-07）")
    w("")
    w(f"Tier 2 - 若有错，08 的放行单会绑到错种子、错源根、错 NAS 或错 MTR 进程，或份额计算与 07 不同；本步只在 PC 与 142 的 s08_production_prep_r1 暂存，不启动生产，可重做 {PLAN}")
    w("Action: none（未签放行单交审查（6）把关一次，再交负责人签；本步不启动 08 生产）")
    w("写于 {{NOW}}（台北时间），会话「CL462 接续」（执行方）。")
    w(f"依据：负责人 08 第 6 步裁定 {RUL8}；延伸到 08 的 07 第 6 步两条裁定 {RUL7}；底稿为已签 07 r2 放行单 {APPR7}。")
    w("")
    w("## 1 结果")
    w("")
    w(f"- 未签放行单 PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json（{rel_sha}…），状态 DRAFT_NOT_RELEASED，无批准记录，20 个份额，8 条说明 {RELS}{RL1}{RL2}{B6}。")
    w(f"- 验收计划在任一工具首跑前写成，摘要于 19:27:11 记下，45 条 claims 全部相符 {PLAN}{PDR}{PCC}；各工具摘要也在首跑前记入运行日志 {LTOOLS}。")
    w(f"- 计划的 10 行全部通过，没有出现清单外差异，没有停报项 {A6}{A7}{B1}{T3}{S2}{P5}。")
    w(f"- 份额计算与噪声抽取与 07 的 AST 完全相同：入口 Production 类里没有任何允许改动，08 门包清单与 07 的 34 行里 31 行相同，其余 3 行是所列 3 对 {A2}{A3}{A4}。")
    w(f"- MTR 在建单时仍在跑（19:27:41 读数）：pid 632320，运行 bb2dada5…，无结束记录，与 07 绑定是同一进程实例与同一运行，所以没有写 none {M5}{M2}{M4}{M3}{B3}。")
    w(f"- 请负责人签字时写明一件事：11:03 第 4 条授权的是 07 的续跑文件，是否延伸到 08；放行单第 5 条照此写明，不写明则 08 的续跑文件另行请示 {RUL1103}{RL3}。")
    w("")
    w("## 2 计划行")
    w("")
    w("| 行 | 结果 | 依据 |")
    w("|---|---|---|")
    w(f"| R1 派生 | 5 份文件由已签 07 r2 计数替换派生（19:27:16），准入模块逐字节复制，留下的 6 行（文档串、注释与准入模块里的一条错误信息）原样列出 | {DT}{D1}{D2}{D4}{D3} |")
    w(f"| R2 重跑 | 输出目录已存在，按设计拒绝，退出码 1 | {R2A}{R2B} |")
    w(f"| R3 AST | 5 个文件 OK，清单比较 OK，门脚本只差 3 个常数，6 个自检都报出，13 项无意外 | {A1}{A3}{A4}{A5}{A6}{A7} |")
    w(f"| R4 MTR 查询 | #2319 只读查询，rc 0，读数见上 | {M1}{M5}{M3} |")
    w(f"| R5 建单 | NAS 绑定只改 2 键，MTR 绑定只改 5 键，放行单对已签 07 r2 恰改 12 键 | {B2}{B4}{B5}{B1} |")
    w(f"| R6 模板检查 | 候选通过，7 个改一字段的拒绝例都被入口自己拒绝 | {T1}{T2}{T3} |")
    w(f"| R7 结束处理桩测试 | 08 模块 9/9，与 07 模块的结果相同 | {S1}{S2}{S07} |")
    w(f"| R8 diff | 入口 16 行、MTR 模块 8 行、门脚本 6 行的改动与计划一致，准入模块相同 | {DIFF}{CN}{CN1}{CN2}{CN3}{CN4} |")
    w(f"| R9 df 与上传 | /tmp3 可用 2507086200 KiB，新目录 mkdir 成功，put 10 个文件，rc 0 | {DF}{U1}{U2}{U3} |")
    w(f"| R10 计划检查 | #2320：12 个摘要 OK，08 生产目录前后都不存在，计划事件 seed 20261008、2915 窗、20 份额、不重试准入 | {P8}{PT}{P1}{P2}{P3}{P4} |")
    w(f"| R10 续 | 实际 NAS 读 6 条路径，plan_check_env 内无写入，find 在 cl807 下无输出（下一行即 plan_check_env 列表） | {P5}{P6}{P7} |")
    w("")
    w("## 3 放行单与绑定")
    w("")
    w(f"- 放行单 {rel_sha}…，PREP_SHA256 {prep_sha}… {RELS}{PREPS}。")
    w(f"- MTR 绑定与 NAS 绑定已暂存 {MTRB}{NASB}。")
    w(f"- 说明第 2 条：三个正式账本在建单前都已存在，08 不会在三者齐备前开始正生产，没有次序变更要记 {RL4}。")
    w(f"- 说明第 4 条写明：若 08 父进程启动时 MTR 已写出结束记录，父进程把它写进 MTR_BASELINE.json 代替时序基线（R7 的 T5 例覆盖）{RL6}{S1}。")
    w(f"- 说明第 7 条：08 生产要等 07 生产退出、MIG 空出才占用，不抢占 {RL5}。")
    w("")
    w("## 4 覆盖边界与披露")
    w("")
    w(f"- 计划检查期间 07 生产在跑，find 剪掉了它的两处写入点；本步没有向它发任何信号，也没有向 142 发验收计划以外的任何东西 {P7}{NOSEND}。")
    w(f"- 生产者摘要从 07 绑定带入，没有重新计算，条件是同一进程实例 {B3}。")
    w(f"- 计数辅助脚本是计划记录之后补写的，原因是第一次显示把行截到 140 字符；它的摘要在首跑前记入运行日志 {HELP}。")
    w(f"- 本报告前三稿未交付，都留在 records/：第一稿与第二稿在过门前自查撤回（措辞不准），第三稿被 v6 门的 SUPERSEDED 一项拒绝（差异文件有一个同名前缀、较新的计数文件）{DR1}{DR2}{DR3}。")
    w(f"- 运行日志里第一稿撤回那一行的时刻是手打的，事后用 stat 核对相同，已在日志里补记更正 {SLIPT}。")
    w(f"- 第四稿被 v6 门的 claims 一项拒绝：门读 claim 正则时去掉行尾空格，一条计数正则因此多数一行，另一条留下孤立的反斜杠；这是本报告生成器自己的正则缺陷，结果没有改动。第四稿（已填时）留在 records/，拒绝回执在报告旁 {DR4}{RCPT1}。")
    w("")
    w("## 5 07 生产现状与下一步")
    w("")
    w(f"- 07 生产最近一次读数（{hm(pg['at'])}）：launcher 在跑，已完成份额 {pg['finished_shares']} / {pg['total_shares']}，看守照每 15 分钟一次继续 {W3}{W2}{W1}。")
    w(f"- 下一步：审查（6）一次把关，再交负责人签字。签字后，08 的启动另照 07 的做法写启动验收计划与启动脚本，等 07 生产退出、MIG 空出再上 {RL5}{RUL8}。")
    w("")
    w(f"SUPERSEDED-OK DIFF_S07R2_S08_PREP.txt the newer DIFF_S07R2_S08_PREP_COUNTS.txt is a per-pair line count made from this diff by count_diff_lines_s08.sh and replaces nothing in it {CN}{HELP}")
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
