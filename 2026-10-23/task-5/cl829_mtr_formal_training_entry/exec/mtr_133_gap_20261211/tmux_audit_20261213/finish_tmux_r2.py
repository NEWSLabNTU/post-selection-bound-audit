"""Builds the claims block of the tmux record from the record files. usage: DRAFT OUT T5 NOW"""
import os, re, sys
draft, out, T5, now = sys.argv[1:]; G = r"cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211"; R = G + r"\records"; K = G + r"\tmux_audit_20261213"
t = open(draft, encoding="utf-8").read(); assert t.count("@@NOW@@") == 1; t = t.replace("@@NOW@@", now); assert "@@" not in t
C = []
def rd(p): return open(os.path.join(T5, p.replace("\\", "/")), encoding="utf-8-sig").read().splitlines()
def sha(c, p, d): C.append((c, "sha | T5\\%s | %s" % (p, d)))
def line(c, p, s, nth=0, kind="line"):
    hit = [i + 1 for i, l in enumerate(rd(p)) if s in l]; assert hit, (c, p, s); assert "|" not in s
    C.append((c, '%s | T5\\%s | %d | contains "%s"' % (kind, p, hit[nth], s))); return hit[nth]
def output(c, p, rx, n):
    k = sum(bool(re.search(rx, l)) for l in rd(p)); assert k == n and "|" not in rx, (c, p, rx, k); C.append((c, "output | T5\\%s | regex %s | exactly %d" % (p, rx, n)))
A9, A3, W9, W3, P9, P3, F = (R + "\\" + n for n in ("ssh139_79_whokeeps_after.txt", "ssh133_79_whokeeps_after.txt", "ssh139_74_whokeeps_before.txt", "ssh133_74_whokeeps_before.txt", "ssh139_75_parts.txt", "ssh133_75_parts.txt", "ssh133_81_fetch_test.txt"))
V, E = R + r"\TMUX_COMPARE_02.txt", R + r"\CERT_END_A_01.txt"
line("C01", V, "139 before working processes 17 kept by {'tmux': 17}"); line("C02", V, "133 before working processes 14 kept by {'tmux': 14}"); line("C03", P9, "KILL_USER_PROCESSES b false"); line("C04", P3, "KILL_USER_PROCESSES b false")
line("C05", G + r"\gate_cl1037\watch_gate_r1.sh", "timeout 150 ssh -o BatchMode=yes -o ConnectTimeout=20"); line("C06", R + r"\ssh139_77_observe_install.txt", "every 1800 queue /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/queue.log"); line("C07", R + r"\ssh133_77_observe_install.txt", "every 1800 queue /var/tmp/thsxw_mtr_womd_share_pkg_20261212/queue.log")
line("C08", V, "139 own windows before 7 after 8 changed or gone 0 new cl1017_t139:obs"); line("C09", V, "133 own windows before 6 after 7 changed or gone 0 new cl1017_t133:obs dense08_follow133:sh"); line("C10", V, "241 working processes of this line 0")
line("C11", K + r"\watch_gate_r3.sh", "for try in 1 2 3 4; do"); sha("C12", K + r"\observe_r1.sh", "d73504f996c23ca1b3216798fd21c61eb191d53600827dc647d567afdf001b9a"); sha("C13", K + r"\reader_r1.sh", "6ec12f32dc121f071a158791ab9c9f62b5967faea755aa78ee90d8d8b4f01ac4"); line("C14", K + r"\observe_r1.sh", "OBS_LIMIT_S:-432000")
line("C15", A9, "OBS_ALIVE 1"); line("C16", F, "OBS_ALIVE 1"); output("C17", R + r"\OBSERVE_TEST_LOCAL_r2.txt", r"^T[123] PASS$", 3); output("C18", R + r"\OBSERVE_TEST_LOCAL_r1.txt", r"^T[13] FAIL", 2)
line("C19", W3, "sshfs thsxw@140.112.28.100:/home /home/thsxw/labdrive_home -o HostKeyAlgorithms=ssh-ed25519 -o StrictHostKeyChecking=ask"); line("C20", W9, "sshfs -o ro,reconnect,ServerAliveInterval=15")
line("C21", P3, '"floor": 3645, "rate_b": 14.56'); line("C22", r"cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\s08_parts.py", "The floor only rises"); line("C23", P3, "PART_END B done 3645"); line("C24", P3, "B_DONE_AND_COPIED 2026-12-13T00:16:48+08:00")
line("C25", E, "ssh139_69_cert.txt rate 15.68 end 12-14 01:39"); line("C26", E, "ssh139_71_now.txt rate 16.04 end 12-14 01:06"); line("C27", E, "all 55.5 %")
line("C28", A3, "2026-12-13T00:08:39+08:00 SQ_TURN PART_END B done 3645"); line("C29", W3, '"all_windows_bitwise_equal": true, "argmax_probs_flips_total": 0, "controls_failed_as_required": true'); line("C30", A3, "SQ_COMPUTED own 06 reg_0p1m seg_5250_5858"); line("C31", A3, "COMPUTED 1 CLAIMED 0 VERIFIED_LOCAL 1 NAS_COPIES 1")
output("C32", F, r"^START_CODE \S+ noise_curve\.py:589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18 noise_reg\.py:4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89 $", 2)
line("C33", A3, "NQ_STOP seed 06: NOISE_DRIVER_HOLD next seg_5250_5858"); line("C34", A3, "OLD_QUEUE_SEGMENTS 0"); line("C35", r"cl1023_gate_mtr_womd_supp34_shared_queue\EST_133_WITH_DENSE08_01.txt", "certificate part ends as projected")
tags = set(re.findall(r"\[(C\d\d)\]", t)); ids = [c for c, _ in C]; assert len(set(ids)) == len(ids) and tags == set(ids), (tags ^ set(ids))
C.append(("N01", "nocode | 执行方对风险、恢复途径、时刻与取舍的判断；没有做的事的说明")); C.sort(key=lambda x: (x[0][0] == "N", x[0]))
open(out, "xb").write((t.rstrip("\n") + "\n\n```claims\n" + "\n".join("%s | %s" % c for c in C) + "\n```\n").encode("utf-8")); print("WROTE", out, len(C), "claims")
