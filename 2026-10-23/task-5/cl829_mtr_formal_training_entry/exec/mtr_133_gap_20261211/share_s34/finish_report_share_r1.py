"""Edits the draft r1 to r2 (a few words) and builds the claims block of the report on the shared rows. usage: DRAFT OUT T5 NOW"""
import os, re, sys
draft, out, T5, now = sys.argv[1:]; G = r"cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211"; R = G + r"\records"
t = open(draft, encoding="utf-8").read(); assert t.count("@@NOW@@") == 1; t = t.replace("@@NOW@@", now)
def sub(a, b):
    global t; assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
sub("第一段曲线等写盘合计约 1.9 秒", "第一段曲线等写盘合计约 2 秒"); sub("最后一段在 19:12:21 [C07]", "最后一段在 19:12:21 [C07][C29]")
sub("139 上还有两个别人的进程。", "139 上还有两个别人的进程（17:18 的快照）[C30]。"); assert "@@" not in t
C = []
def rd(p): return open(os.path.join(T5, p.replace("\\", "/")), encoding="utf-8-sig").read().splitlines()
def line(c, p, s, nth=0):
    hit = [i + 1 for i, l in enumerate(rd(p)) if s in l]; assert hit and "|" not in s, (c, p, s); C.append((c, 'line | T5\\%s | %d | contains "%s"' % (p, hit[nth], s)))
def output(c, p, rx, n):
    k = sum(bool(re.search(rx, l)) for l in rd(p)); assert k == n and "|" not in rx, (c, p, rx, k); C.append((c, "output | T5\\%s | regex %s | exactly %d" % (p, rx, n)))
A, B, P, Q, E, N, S = R + r"\ssh133_92_turn_4.txt", R + r"\ssh139_93_turn_1.txt", R + r"\PROJECTION_SHARE_02.txt", R + r"\SHARE_BOUNDS_01.txt", R + r"\CERT_END_A_05.txt", R + r"\PROJECTION_NOW_02.txt", R + r"\ssh139_83_fetch_1_1.txt"
line("C01", A, "2026-12-13T17:31:21+08:00 SQ_OWN_COMPUTED"); line("C02", A, "2026-12-13T17:31:26+08:00 SQ_CLAIMED 1 08 reg_n2_0p01m seg_0000_0750")
output("C03", A, r"^19811233792 1967317549056 /$", 1); output("C04", A, r"^18070096642048 113997365571584 /home/thsxw/labdrive_home$", 1)
line("C05", P, "CLAIMED by 133: 10, computed 9, rows not claimed 70"); line("C06", B, "CLAIM_TABLE 10 of 80, by 139 0, by 133 10"); output("C07", A, r"SQ_COMPUTED shared 08 reg_n2_0p01m seg_", 8)
line("C08", A, "2026-12-13T19:36:25+08:00 SQ_SEGMENT_START shared 07 amp1_0p3m seg_0750_1500 call 1 checks_running 1")
output("C09", A, r'^101:ZERO_N2_COMPLETE \{"actions": 11603, "all_windows_bitwise_equal": true, .*"controls_failed_as_required": true, .*"windows": 32, "windows_pass": 32\}$', 1)
line("C10", A, "2026-12-13T19:13:15+08:00 SQ_SEGMENT_START shared 07 amp1_0p3m seg_0000_0750"); line("C11", A, "2026-12-13T19:36:15+08:00 SQ_COMPUTED shared 07 amp1_0p3m seg_0000_0750 loop_seconds: 1369.24")
line("C12", P, "SHARED_ROW 07 amp1_0p3m seg_0000_0750 computed 12-13 19:36 loop_seconds 1369.2 rows 855724 rows_per_s 625.0 write_wait 0.0 write_drain 1.9")
line("C13", P, "RANGE 139 fast: all 80 rows computed 12-14 14:32 to 12-14 14:53"); line("C14", P, "RANGE 139 mean: all 80 rows computed 12-14 15:50 to 12-14 16:11"); line("C15", P, "RANGE 139 slow: all 80 rows computed 12-14 17:30 to 12-14 17:51")
line("C16", N, "RANGE both dense_early registered noise 12-14 12:06 to 12-14 13:25; everything 12-14 20:51 to 12-14 21:31")
for c, sp, x in (("C17", "fast", "12-14 09:32"), ("C18", "mean", "12-14 11:18"), ("C19", "slow", "12-14 14:20")): line(c, P, "own work of 139 ends %s; all 80 rows" % x)
line("C20", Q, "ALONE_133 curve segments left 71, rows 53080556, speed 625.0 rows/s, end 12-14 19:35"); line("C21", E, "A at 12-13 19:42 window 3065 actions 1702480 left 329395 all 89.5 %"); line("C22", E, "rate 16.27 end 12-14 01:19")
line("C23", N, "certificate part A ends 12-14 02:08 to 03:27"); line("C24", B, "2026-12-13T19:10:42+08:00 SQ_WAIT the seed-08 certificate part (running)"); output("C25", A, r"^BAD_LINES 0$", 1); output("C26", B, r"^FLAGGED 0$", 1); output("C27", A, r"^DENSE_OWN 0$", 1)
line("C28", Q, "CARD_139 free now 7697 MiB, certificate process 6444 MiB, free without it 14141 MiB, gate 12288 MiB, margin 1853 MiB"); line("C29", A, "2026-12-13T19:12:21+08:00 SQ_COMPUTED shared 08 reg_n2_0p01m seg_3000_3750")
hit = [i + 1 for i, l in enumerate(rd(S)) if l.startswith("APP ") and l.rstrip().endswith("MiB other")]; assert len(hit) >= 2; C.append(("C30", 'line | T5\\%s | %d | contains "MiB other"' % (S, hit[-1])))
tags = set(re.findall(r"\[(C\d\d)\]", t)); ids = [c for c, _ in C]; assert len(set(ids)) == len(ids) and tags == set(ids), (tags ^ set(ids))
C.append(("N01", "nocode | 执行方对风险、恢复途径、外推与安排的判断；没有做的事的说明；断网与读取的范围")); C.sort(key=lambda x: (x[0][0] == "N", x[0]))
open(out, "xb").write((t.rstrip("\n") + "\n\n```claims\n" + "\n".join("%s | %s" % c for c in C) + "\n```\n").encode("utf-8")); print("WROTE", out, len(C), "claims")
