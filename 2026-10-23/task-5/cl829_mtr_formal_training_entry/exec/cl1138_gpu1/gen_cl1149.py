"""Fills the two CL1149 texts with their claims blocks (line claims are looked up by their text).   usage: python -I -B gen_cl1149.py plan|report BODY OUT"""
import hashlib
import re
import sys
from pathlib import Path

T5 = Path("D:/Codex/2026-10-23/task-5")
E, X = "cl829_mtr_formal_training_entry/exec/", "cl829_mtr_formal_training_entry/exec/cl1138_gpu1/"
W = lambda p: "T5\\" + p.replace("/", "\\")
sha = lambda p: hashlib.sha256((T5 / p).read_bytes()).hexdigest()
claims = []


def line(tag, p, needle):
    assert "|" not in needle and '"' not in needle, needle
    for n, x in enumerate((T5 / p).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if needle in x:
            claims.append('%s | line | %s | %d | contains "%s"' % (tag, W(p), n, needle))
            return
    raise SystemExit("%s: not found in %s: %s" % (tag, p, needle))


def digest(tag, p, kind="sha"):
    claims.append("%s | %s | %s | %s" % (tag, kind, W(p), sha(p)))


APP = "cl1149_approve_mtr_womd_s06_241_gpu1_waiter/APPROVAL_CL1149_MTR_WOMD_S06_241_GPU1_WAITER_AND_LAUNCHER.md"
R = X + "records/"
digest("C01", APP)
if sys.argv[1] == "plan":
    F, S, M = R + "ssh241_08_s0708_files.txt", E + "mtr_133_gap_20261211/curves_s28/zero_n2_s08.py", R + "ESTIMATE_MOVE_02.txt"
    line("C02", F, "372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6  /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261008-a0004")
    line("C03", S, "372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6")
    line("C04", F, "b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b  /home/thsxw/mtr_formal_241/evo_nas_s08_a0004")
    line("C05", S, "b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b")
    line("C06", R + "ssh241_05_final_read.txt", "INPUTS_OK shards 5858")
    line("C07", M, "REFERENCE_32_WINDOWS 203 MB")
    line("C08", E + "cl1123_zero/verify_zero_seg.py", "its SHA-256 equals the one the formal LEDGER.jsonl records")
    line("C09", M, "V and R of one seed at least 96.3 GB")
    line("C10", E + "cl1123_zero/sum_zero.py", "from the SEG_VERIFIED.json files of its segments")
    line("C11", M, "SEGMENT_MINUTES 23 to 42")
    line("C12", M, "MOVE  0 segments: 241 -, 133/139 12-14 19:05, all 12-14 19:05 ; others on the cards: 241 -, 133/139 12-15 02:43")
    line("C13", M, "MIXED 0 segments: 241 slow and late: 241 -, 133/139 12-14 19:05, all 12-14 19:05")
    line("C14", M, "MOVE  4 segments: 241 12-14 12:50, 133/139 12-14 18:19, all 12-14 18:19 ; others on the cards: 241 12-14 18:41, 133/139 12-15 01:18, all 12-15 01:18")
    line("C15", M, "MIXED 4 segments: 241 slow and late: 241 12-14 18:41, 133/139 12-14 18:19, all 12-14 18:41")
    line("C16", M, "MOVE  8 segments: 241 12-14 14:22, 133/139 12-14 17:33, all 12-14 17:33 ; others on the cards: 241 12-14 21:31, 133/139 12-14 23:53, all 12-14 23:53")
    line("C17", M, "MIXED 8 segments: 241 slow and late: 241 12-14 21:31, 133/139 12-14 17:33, all 12-14 21:31")
    line("C18", M, "MOVE 12 segments: 241 12-14 15:54, 133/139 12-14 16:47, all 12-14 16:47 ; others on the cards: 241 12-15 00:21, 133/139 12-14 22:28, all 12-15 00:21")
    line("C19", E + "cl1123_zero/claim_row.py", "One exclusive lock file per row (created with O_EXCL), so a row has one owner")
else:
    P, A, S = R + "ssh241_06_preflight.txt", R + "ssh241_07_arm.txt", R + "ssh241_09_state.txt"
    line("C02", P, "PACKAGE_IS_THE_APPROVED_ONE")
    line("C03", P, "MODEL_BUILT_ON_CPU seed 20261006 next step would take cuda:0")
    line("C04", P, "PREFLIGHT_OK seed 20261006")
    line("C05", P, "REFERENCE_SHARD_OK actions 931")
    line("C06", P, "newer than now 0")
    line("C07", A, "W_ARMED pid 3245485 limit_s 54000 poll_s 60")
    line("C08", A, "the Wayformer 07 chain is not over (no EXIT.json)")
    line("C09", S, "STATUS WAITING")
    line("C10", R + "ssh241_03_first_rehearsal.txt", "WCASE PASS G-2 the real Wayformer 07 chain is still running: nothing is started")
    line("C11", P, "ZERO32_RECEIPT newslab-server-241")
    digest("C12", X + "watch_241.sh", "exec")
    digest("C13", X + "read_241_run.sh", "exec")
    line("C14", X + "status_241.py", "CHAIN_GONE_WITHOUT_END_MARK")
    line("C15", R + "TEST_STATUS_PC_01.txt", "TEST_STATUS_PC ALL_PASS 11 of 11")
    line("C16", E + "cl1132_ordercert/cert_check.py", "computed_on=pick.get(")
    line("C17", E + "cl1123_zero/zero_queue.py", "this host may not compute the %s order ledger")
    line("C18", R + "TEST_SPLIT_PC_01.txt", "SPLIT part A windows 20 equal 20")
    digest("C19", X + "split_cert32.py", "exec")
    line("C20", R + "TEST_SPLIT_PC_01.txt", "TEST_SPLIT_PC ALL_PASS 16 of 16")
    line("C21", R + "TEST_SPLIT_PC_01.txt", "CASE PASS the file names part A as the cross-host one")
    line("C22", "cl1123_dispatch_mtr_womd_zero_arms_v_r_k/DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md", "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/*")
    line("C23", "cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch/DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md", "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_order_20261214/*")
    line("C24", "cl1132_gate_reader_answer_and_order_certificate_twin/DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md", "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_ordercert_20261214/*")
    line("C25", R + "ssh241_08_s0708_files.txt", "/home/thsxw/labdrive_home fuse.sshfs")
    digest("C26", X + "PLAN_MOVE_S08_ZERO_SEGMENTS_TO_241_20261214.md")
    line("C27", X + "superseded/GATE_try1_raw.txt", "REFUSE no access block found")
    digest("C28", "cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b/SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md")
    line("C29", E + "cl1123_zero/records/TEST_QUEUE_PC_05.txt", "CASE PASS H-2 fails on one host: no twin there, that host stops, the other host goes on with its rows")
    line("C30", E + "cl1118_inputs/records/M1_M5_CHECK_02.txt", "B 1118911; windows B 2213")
    line("C31", R + "ESTIMATE_01.txt", "139 28.78 (07 certificate), 15.54 with other users' processes on the card")
    line("C32", R + "ESTIMATE_01.txt", "CHECK_MINUTES before each twin 5.9 to 12.4")
body = Path(sys.argv[2]).read_text(encoding="utf-8")
used, have = set(re.findall(r"\[(C\d\d)\]", body)), {c.split(" ")[0] for c in claims}
assert used == have, (sorted(used - have), sorted(have - used))
claims.append("N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数相减得到的差")
Path(sys.argv[3]).write_bytes((body.rstrip() + "\n\n```claims\n" + "\n".join(claims) + "\n```\n").encode("utf-8"))
print(hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest(), sys.argv[3])
