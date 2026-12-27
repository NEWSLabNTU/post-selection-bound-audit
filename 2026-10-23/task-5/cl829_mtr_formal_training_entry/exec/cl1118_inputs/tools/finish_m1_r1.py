"""Builds the claims block of the M-1 to M-5 delivery; every claim is checked against its file here. usage: DRAFT OUT T5"""
import hashlib, os, re, sys
draft, out, T5 = sys.argv[1:]; E = r"cl829_mtr_formal_training_entry\exec"; I = E + r"\cl1118_inputs"; K = I + r"\records\M1_M5_CHECK_02.txt"
t = open(draft, encoding="utf-8").read(); C = []
def sub(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)
sub("各根的读回回执是生成当天逐片读过后写的 [C16][N01]。", "各根的读回是账本写完后当天做的，读回代码逐片核摘要，不同就停 [C16][N01]。")
full = lambda p: os.path.join(T5, p.replace("\\", "/")); rd = lambda p: open(full(p), encoding="utf-8-sig").read().splitlines()
def line(c, p, s):
    hit = [i + 1 for i, l in enumerate(rd(p)) if s in l]; assert len(hit) >= 1 and "|" not in s, (c, p, s); C.append((c, 'line | T5\\%s | %d | contains "%s"' % (p, hit[0], s)))
def sha(c, p, want=None):
    h = hashlib.sha256(open(full(p), "rb").read()).hexdigest(); assert want in (None, h), (c, h); C.append((c, "sha | T5\\%s | %s" % (p, h)))
sha("C01", r"cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md", "b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a")
sha("C02", I + r"\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md", "606a2b364d8187cff85e3834f7b7d8f88a23d6d2a2304ded10f0753da5756c71")
for c, n in (("C03", "ssh241_02_facts"), ("C04", "ssh139_02_facts"), ("C05", "ssh133_02_facts"), ("C06", "ssh241_03_inputs_rest")): sha(c, I + "\\records\\" + n + ".txt")
sha("C07", K); line("C08", K, "TOTAL checks 31, different 0")
for a, b, s, h in (("C09", "C10", "06", "241"), ("C11", "C12", "07", "139"), ("C13", "C14", "08", "139")):
    line(a, K, "SAME M1 %s on %s: four files in place, 4 of 4 digests equal the delivered list" % (s, h)); line(b, K, "SAME M1 %s shards 5858, bytes 55019428180, ledger rows 5858, actions 3150786, no missing and no extra shard" % s)
line("C15", K, "SAME M1 window order of three formal ledgers, two certificates and both input lists"); line("C16", E + r"\label_free_throughput_20261206\nuplan\deploy_1\tree\cl131_post_seed2_tools\tools\cl131\ledger.py", "raise InvariantFailed('ledger shard SHA mismatch")
line("C17", K, "SAME M1 the seed-07 program on the PC has the digest in the header"); line("C18", K, "SAME M1 the seed-08 program filled from the template on the PC has the digest in the header"); line("C19", K, "M2 06 window 637f20cafde22ff8 shard")
line("C20", K, "SAME M2 field names, dtypes and shapes of the same window in the three formal ledgers: 12 fields"); line("C21", K, "SAME M2 ledger version of the three seeds mtr-query-ledger-1")
F = [("side_json", None, "[336261]"), ("traj", "<f4", "[931, 64, 30, 2]"), ("probs", "<f4", "[931, 64]"), ("kept_ids", "<i8", "[931, 6]"), ("kept_traj", "<f4", "[931, 6, 30, 2]"), ("top1", "<i2", "[931]"), ("a_type", None, "[931]"), ("o_slot", "<i2", "[931]"), ("i_index", "<i4", "[931]"), ("w_center_objects_world", "<f4", "[10]"), ("w_map_center", "<f4", "[3]"), ("w_track_index_to_predict", "<i8", "[]")]
for i, (n, d, s) in enumerate(F):
    l = [x for x in rd(K) if x.startswith("M2 FIELD %s " % n)]; assert len(l) == 1 and l[0].endswith(s); line("C%d" % (22 + i), K, "M2 FIELD %s %s %s" % (n, d, s) if d else "M2 FIELD " + n)
    row = [x for x in t.splitlines() if x.startswith("| %s " % n)]; assert len(row) == 1 and (s == "[]" or "(" + s[1:-1] + ")" in row[0]) and (d is None or d in row[0]), n
sha("C34", I + r"\M2_SHARD_HEADERS_20261213.json"); line("C35", K, "SAME M2 certificate fields beside side_json equal the formal ones for the same window")
line("C36", K, "M2 NOISE n1 rows_of_window 248 windows_in_segment 429"); line("C37", K, "try_index <i4 [248]; theta <f8 [248, 31]"); line("C38", K, "i_index <i4 [280]; theta <f8 [39]")
line("C39", E + r"\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv", "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal"); line("C40", K, "SAME M3 part A covers 0 to 3284 so far (its end is 3644), part B covers 3645 to 5857, no overlap")
line("C41", K, "SAME M3 actions A 1827440 so far of 2031875, B 1118911; windows B 2213"); line("C42", K, "SAME M3 part B on the NAS: four files, shard count 2213 and bytes 19541068152 equal those on 133")
line("C43", K, "SAME M3 part headers equal in everything but the checkpoint path"); line("C44", K, "SAME M3 part run identities equal in everything but host, part, start time and checkpoint path"); line("C45", K, "on both hosts and in both run identities")
line("C46", E + r"\mtr08_ledgers_139_20261211\s08_r2\womd_production_s08_r2_TEMPLATE.py", '{"merged_parts": info, "part_A"'.replace('"', '"') if False else "merged_parts"); line("C47", K, "SAME M3 seed 06 joined certificate: 8 parts, contiguous 0 to 5858, actions add to 3150786")
line("C48", K, "SAME M4 241: INPUT.json a49f2062 and SELECTION.json 630de8a2 equal the build receipt 6aeb1dc8"); line("C49", K, "SAME M4 139: INPUT.json a49f2062 and SELECTION.json 630de8a2 equal the build receipt 6aeb1dc8")
line("C50", K, "SAME M4 241: both digests equal the run identity and header of seed 06"); line("C51", K, "SAME M4 139: both digests equal the run identity and header of seed 07 and 08"); sha("C52", I + r"\M1_M5_FACTS_20261213.tsv")
line("C53", K, "SAME M4 241: 5858 window files, 11615748084 bytes, none missing, none extra, same order and digests as SELECTION.json"); line("C54", K, "SAME M4 139: 5858 window files, 11615748084 bytes, none missing, none extra, same order and digests as SELECTION.json")
line("C55", K, "SAME M4 241: all 5858 window files hashed (5126, then 732), 0 differ"); line("C56", K, "SAME M4 139: all 5858 window files hashed, 0 differ"); line("C57", K, "(from BUILD_RECEIPT.json, not opened)")
line("C58", E + r"\label_free_throughput_20261206\nuplan\deploy_1\tree\label_free_entry\work\editor.py", "S0, one D(o) per occupied non-target slot, and the full K x L grid of R(o,i)"); line("C59", K, "SAME M5 actions 3150786 = 5858 native + 148468 deletions + 2996460 replacements; an order ledger would need 148468 forwards per seed")
line("C60", r"cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md", "WOMD order comparison"); line("C61", I + r"\records\M1_M5_CHECK_01.txt", "TOTAL checks 31, different 1")
tags = set(re.findall(r"\[(C\d\d)\]", t)); ids = [c for c, _ in C]; assert len(set(ids)) == len(ids) and tags == set(ids), (tags ^ set(ids)); assert "|u1" not in t and "|i1" not in t
C.append(("N01", "nocode | 执行方对风险、恢复途径、读取范围、安排与建议的说明；没有做的事的说明")); C.sort(key=lambda x: (x[0][0] == "N", x[0]))
open(out, "xb").write((t.rstrip("\n") + "\n\n```claims\n" + "\n".join("%s | %s" % c for c in C) + "\n```\n").encode("utf-8")); print("WROTE", out, len(C), "claims")
