"""Builds the claims block of the CL1037 report. usage: DRAFT OUT T5 NOW   (pattern of tmux_audit_20261213/finish_tmux_r2.py)"""
import os, re, sys
draft, out, T5, now = sys.argv[1:]; X = r"cl829_mtr_formal_training_entry\exec"; G = X + r"\mtr_133_gap_20261211"; R = G + r"\records"
t = open(draft, encoding="utf-8").read(); assert t.count("@@NOW@@") == 1; t = t.replace("@@NOW@@", now); assert "@@" not in t
C = []
def rd(p): return open(os.path.join(T5, p.replace("\\", "/")), encoding="utf-8-sig").read().splitlines()
def sha(c, p, d): C.append((c, "sha | T5\\%s | %s" % (p, d)))
def line(c, p, s, nth=0, at=None):
    hit = [i + 1 for i, l in enumerate(rd(p)) if s in l]; assert hit and "|" not in s, (c, p, s); n = at or hit[nth]; assert n in hit, (c, n, hit)
    C.append((c, 'line | T5\\%s | %d | contains "%s"' % (p, n, s)))
def output(c, p, rx, n):
    k = sum(bool(re.search(rx, l)) for l in rd(p)); assert k == n and "|" not in rx, (c, p, rx, k); C.append((c, "output | T5\\%s | regex %s | exactly %d" % (p, rx, n)))
F9, F3, SP, CE, PR, Q = R + r"\ssh139_82_fetch_now.txt", R + r"\ssh133_82_fetch_now.txt", R + r"\SPACE_NOW_01.txt", R + r"\CERT_END_A_03.txt", R + r"\PROJECTION_NOW_02.txt", G + r"\share_s34\share_queue_r1.sh"
D, M = r"cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md", X + r"\label_free_throughput_20261206\womd"
sha("C01", r"cl1037_gate_supp35_mtr_womd_noise_reg\GATE_CL1037_SUPP35_MTR_WOMD_NOISE_REG.md", "e8df3891096fce20032260d635d2160e0f65a50a55f8f416fcd5f80d3980d346")
line("C02", SP, "start 206.9 GB; 15 of 16 pass, stops before seed 06 N2 0.01 m 3000-3750"); line("C03", SP, "start 201.4 GB; 12 of 16 pass, stops before seed 06 N2 0.01 m 5250-5858")
line("C04", Q, 'NOISE_DRIVER_SPACE_LOW*) every "SQ_SPACE_LOW $row: $why"; sleep "$RETRY"'); line("C05", PR, "RANGE 139only dense_late registered noise 12-14 13:55 to 12-14 15:14; everything 12-15 20:02 to 12-15 21:21")
output("C06", F3, r'^ZERO_N2_COMPLETE \{"actions": 11603, "all_windows_bitwise_equal": true, "argmax_probs_flips_total": 0, "controls_failed_as_required": true.*"windows": 32', sum('ZERO_N2_COMPLETE {"actions": 11603' in l and l.startswith("ZERO_N2") for l in rd(F3)))
line("C07", F9, "2026-12-13T09:10:24+08:00 SQ_WAIT the seed-08 certificate part (running)"); line("C08", CE, "rate 14.29 end 12-14 03:27"); line("C09", F3, "2026-12-13T09:19:12+08:00 SQ_WAIT card free_mib 31251 dense yes")
line("C10", F3, "2026-12-13T02:19:01+08:00 SQ_ITEM_COMPUTED 06 reg_0p1m"); line("C11", F3, "COMPUTED 4 CLAIMED 0 VERIFIED_LOCAL 4 NAS_COPIES 4", -1)
output("C12", F3, r"^START_CODE \S+ noise_curve\.py:589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18 noise_reg\.py:4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89 $", 4)
line("C13", F9, "COMPUTED 0 CLAIMED 0 VERIFIED_LOCAL 0 NAS_COPIES 0", -1); line("C14", F3, "2026-12-13T00:08:39+08:00 SQ_TURN PART_END B done 3645"); line("C15", F3, "NQ_STOP seed 06: NOISE_DRIVER_HOLD next seg_5250_5858", -1); line("C16", F3, "OLD_QUEUE_SEGMENTS 0", -1)
line("C17", CE, "A at 12-13 10:02 window 1994 actions 1135810 left 896065 both parts 71.6 %"); line("C18", CE, "rate 15.64 end 12-14 01:57"); line("C19", CE, "rate 15.43 end 12-14 02:10")
line("C20", PR, "RANGE both dense_early registered noise 12-14 12:06 to 12-14 13:25; everything 12-14 20:51 to 12-14 21:31"); line("C21", PR, "RANGE both dense_late registered noise 12-14 12:06 to 12-14 14:23; everything 12-15 01:41 to 12-15 06:18")
line("C22", PR, "DenseTNT ledger started on 133 between 12-13 01:42 and 01:58 and takes 20.4 to 28.4 h"); line("C23", SP, "USED since 02:28: 23.5 GB; the whole seed-07 ledger directory of DenseTNT is 29.0 GB"); line("C24", PR, "measured loops 7712 s, model 9188 s, ratio 0.84")
line("C25", R + r"\ssh139_71_now.txt", "SUB /var/tmp/thsxw_mtr_womd07_139_noise_20261212/noise files 41 shards 0 bytes 2234891"); line("C26", R + r"\ssh139_71_now.txt", "s07_noise_0p1m_20261212: segments SUPERSEDED_float32_20261212.json")
sha("C27", D, "e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a"); line("C28", D, "在本页签字之后写，第一个 MTR 标签之前冻结", at=261); line("C29", D, "MTR on WOMD is registered with MTR's WOMD readings", at=302); output("C30", r"cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md", "MTR", 0)
line("C31", X + r"\mtr_dev_input_20261212\package_r1\label_free_entry\work\entry.py", "'scientific_ledger': False", at=148); line("C32", M + r"\gpu0_a0016_20261209\womd_production_s06.py", '"scientific_ledger": False', at=91); line("C33", M + r"\tools\womd_production_s07_139_20261210.py", '"scientific_ledger": False', at=111); line("C34", X + r"\mtr08_ledgers_139_20261211\s08_r2\womd_production_s08_r2_TEMPLATE.py", '"scientific_ledger": False', at=108)
line("C35", X + r"\eval_4090_production_20261212\chain_r3\noise\ledger_4090_r3.py", "'scientific_ledger': job['purpose'] == 'production'", at=417); line("C36", X + r"\mtr_scoring_20261212\delta\delta_mtr_lock.py", "header['scientific_ledger'] is not True", at=57)
line("C37", M + r"\gpu0_a0016_20261209\MTR_WOMD06_PRODUCTION_WALK_EVIDENCE_20261209_EN.md", "2026-12-09 14:00:46 Taipei", at=3); line("C38", R + r"\ssh241_s06_mainline.txt", "READBACK_PASS formal 5858 3150786", at=8); line("C39", R + r"\ssh139_03_size_stdout.txt", "READBACK_PASS formal 5858 3150786", at=9)
line("C40", r"cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md", "发出即放行这两份账本", at=11); line("C41", R + r"\ssh139_41_formal_A.txt", "READBACK_PASS formal 5858 3150786", at=15); line("C42", R + r"\ssh139_03_size_stdout.txt", "LEDGER_STAGE_START formal 2026-12-10T16:25:12+08:00"); line("C43", X + r"\server_todo_womd_20261211\SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md", "139 的 07 账本，放行原件本会话都没有见到", at=75)
line("C44", F3, "NOISE_PROCESS_MEMORY readings 10 largest_mib 6754"); line("C45", G + r"\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md", "卡上空闲不到 12,288 MiB 时就等", at=17); line("C46", F9, "24982 MiB, 7128 MiB")
output("C47", R + r"\ssh139_63_share_job.txt", r"^QCASE Q(2 FAIL 06|4 FAIL 06|13 FAIL 06)".replace("|", "") if False else r"^QCASE Q\d+ FAIL ", 3); output("C48", R + r"\ssh139_64_share_job.txt", r"^SHARE_QUEUE_REHEARSAL_ALL_PASS$", 1); line("C49", G + r"\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md", "只能空等或插队", at=33)
output("C50", F9, r"^SNAPSHOT_END \d+ rc 0$", 19)
sha("C51", G + r"\reg_s35\noise_reg.py", "4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89"); sha("C52", G + r"\curves_s28\noise_curve.py", "589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18")
tags = set(re.findall(r"\[(C\d\d)\]", t)); ids = [c for c, _ in C]; assert len(set(ids)) == len(ids) and tags == set(ids), (tags ^ set(ids))
assert sum(bool(re.search(r"^SNAPSHOT_END \d+ rc 0$", l)) for l in rd(F3)) == 19 and max(int(m.group(1)) for l in rd(F3) if (m := re.search(r"largest_mib (\d+)", l))) == 6754
C.append(("N01", "nocode | 执行方对风险、恢复途径、外推、取舍与建议的判断；没有做的事的说明；搜索范围")); C.sort(key=lambda x: (x[0][0] == "N", x[0]))
open(out, "xb").write((t.rstrip("\n") + "\n\n```claims\n" + "\n".join("%s | %s" % c for c in C) + "\n```\n").encode("utf-8")); print("WROTE", out, len(C), "claims")
