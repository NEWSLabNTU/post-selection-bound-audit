"""Builds the claims block of the CL1067 report. usage: DRAFT OUT T5 NOW   (pattern of gate_cl1037/finish_report_r2.py)"""
import os, re, sys
draft, out, T5, now = sys.argv[1:]; X = r"cl829_mtr_formal_training_entry\exec"; G = X + r"\mtr_133_gap_20261211"; R, V = G + r"\records", G + r"\reserve_cl1067"
t = open(draft, encoding="utf-8").read(); assert t.count("@@NOW@@") == 1; t = t.replace("@@NOW@@", now); assert "@@" not in t
C = []
def rd(p): return open(os.path.join(T5, p.replace("\\", "/")), encoding="utf-8-sig").read().splitlines()
def sha(c, p, d): C.append((c, "sha | T5\\%s | %s" % (p, d)))
def line(c, p, s, nth=0):
    hit = [i + 1 for i, l in enumerate(rd(p)) if s in l]; assert hit and "|" not in s, (c, p, s); C.append((c, 'line | T5\\%s | %d | contains "%s"' % (p, hit[nth], s)))
def output(c, p, rx, n):
    k = sum(bool(re.search(rx, l)) for l in rd(p)); assert k == n and "|" not in rx, (c, p, rx, k); C.append((c, "output | T5\\%s | regex %s | exactly %d" % (p, rx, n)))
B, S, A, W, P = R + r"\ssh133_84_reserve_before.txt", R + r"\ssh133_85_reserve_set.txt", R + r"\ssh139_86_ledgers.txt", R + r"\ssh241_87_ledger06.txt", R + r"\SPACE_LEFT_01.txt"
D = r"cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md"; H = V + r"\LEDGER_HEADERS_COMPARED_01.txt"
OLD, NEW = "8fa0199dcf5e9a6c9605e2696644e2df1a001abcb4c4aa4bed149adc3c59581a", "26805bf396cbbe329d9b4224458dae5659df38419c78d52c0b42ca7ae686dca4"
sha("C01", r"cl1067_gate_cl1037_report_mtr_womd_reserve133\GATE_CL1067_MTR_WOMD_REPORT_AND_RESERVE133.md", "3db80e42c22cf4609d4903f19406226c25495c8c2cacc7aa6e25c6116c12e609")
line("C02", D, "2026-12-13T11:54:23 正常结束，退出码 0"); line("C03", D, "结束后的读回核对全过"); sha("C04", D, "d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac"); output("C05", B, r"^DENSE_OWN 0$", 1)
output("C06", S, r"^SET_OK files 6 2026-12-13T14:56:27", 1); line("C07", G + r"\reg_s35\noise_reg_driver.sh", 'cp "$T/RESERVE.json" "$R/RESERVE.json"')
output("C08", S, r'^BEFORE \S+/RESERVE\.json ' + OLD + r' \{"components": \{"dense_08_ledger": 29016860839\}\}$', 6); output("C09", S, r'^AFTER  \S+/RESERVE\.json ' + NEW + r' \{"components": \{"dense_08_ledger": 0\}\} at 2026-12-13T14:56:27\S+ backup ' + OLD + "$", 6)
output("C10", V + r"\TEST_SET_02.txt", r"^TEST \w+ PASS$", 5); output("C11", S, r'^GATE_NOW seed 07 root reg_0p1m SPACE_GATE .*"free": 99432869888, .*"need": 18539354342, "pass": true, "range": \[3000, 3750\], "reserve": 0, "reserve_components": \{"dense_08_ledger": 0\}', 1); output("C12", S, r'^GATE_NOW .*"pass": true, .*"reserve": 0, ', 4)
output("C13", B, r"^SPACE_LOW_LINES 0$", 1); line("C14", P, "LEFT reserve 29.0 GB: 6 of 10 remaining own segments pass, stops before seed 06 N2 0.01 m 5250-5858"); line("C15", P, "LEFT reserve 0.0 GB: 10 of 10 remaining own segments pass, all; free at the end 19.8 GB"); line("C16", P, "FALL_REST 11:56 to 14:20 in all -0.001 GB")
output("C17", B, r'^ZERO_N2_COMPLETE \{"actions": 11603, "all_windows_bitwise_equal": true, "argmax_probs_flips_total": 0, "controls_failed_as_required": true.*"windows": 32', 2)
line("C18", B, "2026-12-13T02:19:01+08:00 SQ_ITEM_COMPUTED 06 reg_0p1m"); line("C19", B, "2026-12-13T13:54:49+08:00 SQ_ITEM_COMPUTED 08 reg_0p1m"); output("C20", S, r'^GATE_NOW seed 07 root reg_0p1m .*"segment": "seg_4500_5250".*"segment": "seg_5250_5858"', 2)
def led(c1, c2, c3, p, d1, d2, n): output(c1, p, r"^FILE LEDGER\.jsonl \d+ .* " + d1 + "$", 1); output(c2, p, r"^FILE READBACK\.json \d+ .* " + d2 + "$", 1); line(c3, p, "%d:READBACK_PASS formal 5858 3150786" % n)
led("C21", "C22", "C23", W, "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87", "2641fff5b186eb0d5a7a8e752de28fdd3b1d154ab8901dc2a2b64edd6a18e5d7", 65)
led("C24", "C25", "C26", A, "3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4", "a4d703562490b9822784a349942fc78afb4d67994962988ef359f3211eaa6254", 64)
led("C27", "C28", "C29", A, "0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55", "e12d4d93b8e07c1a8271c577c73305d8bfa2185e2c7cfdf51ac39e7549cabcf5", 100)
sha("C30", V + r"\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv", "c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506"); line("C31", H, "TABLE rows 3, per seed 5858 windows and 3150786 actions, LEDGER.jsonl written before READBACK.json, READBACK_PASS in the run log")
output("C32", A, r"^LEDGER_LINES 5858 SHARDS 5858 SHARD_DIGESTS_IN_LEDGER 5858$", 2); line("C33", H, "HEADER fields 37, equal in the three seeds 28, different: code.production_s07.py code.production_s08.py code.s08_parts.py code.womd_production_s06.py model.checkpoint model.checkpoint_sha256 model.run_config_sha256 model.run_identity model.seed")
line("C34", R + r"\ssh241_s06_ref_push_stdout.txt", "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87"); line("C35", G + r"\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md", "3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4")
tags = set(re.findall(r"\[(C\d\d)\]", t)); ids = [c for c, _ in C]; assert len(set(ids)) == len(ids) and tags == set(ids), (tags ^ set(ids))
C.append(("N01", "nocode | 执行方对风险、恢复途径、外推与安排的判断；没有做的事的说明；比对与读取的范围")); C.sort(key=lambda x: (x[0][0] == "N", x[0]))
open(out, "xb").write((t.rstrip("\n") + "\n\n```claims\n" + "\n".join("%s | %s" % c for c in C) + "\n```\n").encode("utf-8")); print("WROTE", out, len(C), "claims")
