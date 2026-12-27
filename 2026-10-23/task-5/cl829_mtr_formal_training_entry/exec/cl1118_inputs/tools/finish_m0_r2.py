"""Builds the claims block of the M-0 delivery from the draft; every claim is checked against its file here. usage: DRAFT OUT T5"""
import hashlib, os, re, sys
draft, out, T5 = sys.argv[1:]; E = r"cl829_mtr_formal_training_entry\exec"; I = E + r"\cl1118_inputs"; R = E + r"\mtr_133_gap_20261211\records"
t = open(draft, encoding="utf-8").read(); C = []
full = lambda p: os.path.join(T5, p.replace("\\", "/")); rd = lambda p: open(full(p), encoding="utf-8-sig").read().splitlines()
def line(c, p, s, kind="line"):
    hit = [i + 1 for i, l in enumerate(rd(p)) if s in l]; assert len(hit) >= 1 and "|" not in s, (c, p, s); C.append((c, '%s | T5\\%s | %d | contains "%s"' % (kind, p, hit[0], s)))
def sha(c, p, want=None):
    h = hashlib.sha256(open(full(p), "rb").read()).hexdigest(); assert want in (None, h), (c, h); C.append((c, "sha | T5\\%s | %s" % (p, h)))
def output(c, p, rx, n):
    k = sum(bool(re.search(rx, l)) for l in rd(p)); assert k == n and "|" not in rx, (c, p, rx, k); C.append((c, "output | T5\\%s | regex %s | exactly %d" % (p, rx, n)))
A, B, N = I + r"\records\ssh133_01_m0.txt", I + r"\records\ssh139_01_m0.txt", I + r"\records\M0_NUMBERS_01.txt"
S = r"cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md"; D1 = r"cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md"
D4 = r"cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md"; L18 = r"cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md"; TF = R + r"\ssh139_54_tfull.txt"
sha("C01", r"cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md", "b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a"); sha("C02", A); sha("C03", B)
line("C04", N, "SEED 07 every planned noise item ends 12-14 08:55 to 12-14 13:22"); line("C05", N, "SEED 06 every planned noise item ends 12-14 10:41 to 12-14 14:41"); line("C06", N, "SEED 08 every planned noise item ends 12-14 14:31 to 12-14 17:36")
line("C07", D1, "零幅时按正式账本的分批重做完整账本，每个动作与正式账本同键的动作逐位一致"); line("C08", S, "Require exact zero-amplitude full-ledger replay"); line("C09", D4, "N2 零幅全账本逐动作逐位一致（闸 V")
output("C10", I + r"\M0_NOISE_LEDGER_TABLE_20261213.tsv", r"^0[678]\sN2 zero, whole ledger \(gate V\)\s0\syes\snot in the plan\s0\s0\s0\s11603\s3150786\s0\.37\s", 3)
line("C11", D1, "用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向"); output("C12", I + r"\M0_NOISE_LEDGER_TABLE_20261213.tsv", r"^0[678]\sN1/N1b zero, all batches \(gate R\)\s0\syes\snot in the plan\s0\s0\s0\s0\s2996460\s0\.0\s", 3)
line("C13", S, "36,420,498 per seed for WOMD"); line("C14", N, "ARMS 8 N1-type + 2 N2 = 30273252; plus R (one N1-type) and V (one N2) = 36420498"); line("C15", N, "SIGNED workload per seed for WOMD 36420498, equal to 12 arms: True")
line("C16", r"cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md", "零幅 32 窗核对照旧"); line("C17", r"cl1117_gate_reader_stage_h_and_mtr_noise_order\GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER_r2.md", "MTR 的附录没有这个分法")
line("C18", L18, "这句话就是这次修改的签字"); line("C19", L18, "噪声部分照第 2 节改为每颗两次读取：主线一次，噪声一次"); line("C20", r"cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md", "其中 MTR 那份要改已签的附录 W，需要你签字"); line("C21", L18, "读取（审查方据第 1、2 条写出的执行方式）")
line("C22", N, "ROWS one N1 or N1b arm 2996460, one N2 arm 3150786"); sha("C23", I + r"\M0_NOISE_LEDGER_TABLE_20261213.tsv"); sha("C24", N); line("C25", N, "SEGMENTS verified 35, of these with an equal receipt on the NAS 35")
line("C26", D4, "在 L_w ≥ 32 的窗口上，N1 每个槽位取抽次 0–31，N1b 取前 448 次"); line("C27", S, "At K=31 the N1 prefix is 32 draws per slot and N1b prefix 992")
line("C28", N, "TABLE80 08 reg_n2_0p01m 8; 07 amp1_0p3m 8; 07 amp2_1p0m 8; 07 amp3_3p0m 8; 06 amp1_0p3m 8; 06 amp2_1p0m 8; 06 amp3_3p0m 8; 08 amp1_0p3m 8; 08 amp2_1p0m 8; 08 amp3_3p0m 8"); line("C29", N, "CLAIMED 16 of 80, computed 15")
J = R + r"\ssh241_s06_join_verify.txt"; line("C30", J, "READBACK_PASS certificate 5858 3150786"); line("C31", J, "3a993c2f059edc773ac51edaaf0da4c3279ac0960d1caca4ee271d1a2521aaa2  /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/LEDGER.jsonl")
line("C32", R + r"\ssh139_10_waiter_stdout.txt", "READBACK_PASS certificate 5858 3150786"); line("C33", B, "SHA LEDGER.jsonl 73c0518d361d7095cdf9c6291888ef680fc2e0b64e73c98f47c552a537118a0f lines 5858")
line("C34", N, "CERT part B windows 2213 actions 1118911; part A window 3275 actions 1822372 of 2031875; both 93.4 %"); line("C35", A, "/var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B shards 2213"); line("C36", A, "B_DONE_AND_COPIED 2026-12-13T00:16:48+08:00")
line("C37", N, "CERT rate since 10:02 16.16 actions/s, part A ends 12-14 01:30 (PC clock)"); line("C38", N, "CERT rate since 19:42 15.54 actions/s, part A ends 12-14 01:39 (PC clock)"); line("C39", TF, "T_FULL PASS windows 5858 rows 39416958 rows_differing 0")
line("C40", E + r"\mtr_133_gap_20261211\reg_s35\t_full.py", "compares every field of every row bit"); line("C41", D1, "K 键的往返（不用模型）"); line("C42", D1, "对全部正幅预测的存储逐文件取 SHA 并写进冻结记录"); line("C43", S, "WOMD order comparison")
line("C44", E + r"\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv", "READBACK_PASS formal 5858 3150786"); line("C45", TF, "T_ROWS n2 0.0 expected 3150786 checked 3150786")
line("C46", N, "COST on 133 per seed: V 1.64 h, R 1.32 h; three seeds 8.9 h on this card; on both cards 4.3 to 5.3 h"); line("C47", N, "APPENDED 139 fast: R and V of three seeds on both cards 4.3 h, end 12-14 18:48 to 12-14 18:53"); line("C48", N, "APPENDED 139 slow: R and V of three seeds on both cards 5.3 h, end 12-14 22:49 to 12-14 22:54")
sha("C49", I + r"\M0_CERTIFICATE_DIGESTS_20261213.tsv")
# every time range of table 1 is in the TSV
rows = [l.split("\t") for l in rd(I + r"\M0_NOISE_LEDGER_TABLE_20261213.tsv")[1:]]; short = lambda a, b: a[6:] if a == b else a[6:] + "–" + b[6:]
for r in rows:
    if r[4] in ("in progress", "queued"): assert short(r[12], r[13]) in t, r[:14]
tags = set(re.findall(r"\[(C\d\d)\]", t)); ids = [c for c, _ in C]; assert len(set(ids)) == len(ids) and tags == set(ids), (tags ^ set(ids))
C.append(("N01", "nocode | 执行方对风险、恢复途径、外推、安排与建议的说明；没有做的事的说明；读取的范围"))
open(out, "xb").write((t.rstrip("\n") + "\n\n```claims\n" + "\n".join("%s | %s" % c for c in C) + "\n```\n").encode("utf-8")); print("WROTE", out, len(C), "claims")
