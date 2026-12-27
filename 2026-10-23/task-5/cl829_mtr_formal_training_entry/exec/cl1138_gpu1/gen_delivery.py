"""Fills DELIVERY_BODY.md (digests, queue table, free space) and appends the claims block; every line claim is looked up by its text.   usage: python -I -B gen_delivery.py BODY OUT"""
import hashlib
import re
import sys
from pathlib import Path

T5 = Path("D:/Codex/2026-10-23/task-5")
E = T5 / "cl829_mtr_formal_training_entry/exec"
G = "cl829_mtr_formal_training_entry/exec/"
X = G + "cl1138_gpu1/"
sha = lambda p: hashlib.sha256((T5 / p).read_bytes()).hexdigest()
W = lambda p: "T5\\" + p.replace("/", "\\")
claims = []


def line(tag, p, needle, show=None):
    for n, x in enumerate((T5 / p).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if needle in x:
            assert "|" not in needle and '"' not in needle, needle
            claims.append('%s | line | %s | %d | contains "%s"' % (tag, W(p), n, needle))
            return x
    raise SystemExit("%s: not found in %s: %s" % (tag, p, needle))


def digest(tag, p, kind="sha"):
    claims.append("%s | %s | %s | %s" % (tag, kind, W(p), sha(p)))


R, RX = X + "records/ssh241_05_final_read.txt", X + "records/"
digest("C02", "cl1138_supp_mtr_womd_s06_leg_on_241_gpu1/SUPP02_CL1124_CL1132_CL1123_MTR_WOMD_LEG_ON_241_GPU1.md")
digest("C03", "cl1132_gate_reader_answer_and_order_certificate_twin/DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md")
digest("C04", "cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers/SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md")
line("C05", G + "label_free_throughput_20261206/womd/gpu0_a0016_20261209/launch_full_ledger_s06_gpu0_20261209.sh", "PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python")
line("C06", G + "handoff_20261206/recovery16/observed/6249/MTR_WOMD_S20261006_NAS.json", "/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet")
line("C07", R, "the Wayformer 07 chain is not over (no EXIT.json)")
digest("C08", X + "wait_241.py", "exec")
digest("C09", X + "run_241.sh", "exec")
digest("C10", X + "build_03/arm_241.sh", "exec")
digest("C11", X + "build_03/pkg_241/PACKAGE_SHA256.txt")
line("C12", X + "wait_241.py", "the start needs two looks in a row that hold")
line("C13", "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/waiter.py", "(work / 'EXIT.json').write_text(json.dumps(dict(status='completed', time=now())) + '\\n')")
line("C14", X + "wait_241.py", "NEED_MIB = 12288")
line("C15", X + "wait_241.py", "NEED_BYTES = 400_000_000_000")
line("C16", X + "wait_241.py", "LIMIT_S = 54_000")
line("C17", "cl1005_multi_object_autobot_dev/womd_port/cl1121_gpu_read/ESTIMATE.txt", "27195.8")
for tag, name in (("C18", "WCASE PASS G-2 the real Wayformer 07 chain is still running: nothing is started"), ("C19", "WCASE PASS G-2 free memory below the line: nothing is started"), ("C20", "WCASE PASS G-2 the run folder exists: refused at once"),
                  ("C21", "WCASE PASS G-3 the limit is reached while every condition holds: nothing is started, a record stays")):
    line(tag, R, name)
line("C22", G + "cl1123_zero/records/TEST_QUEUE_PC_05.txt", "CASE PASS G-1 one bit of one action differs on this card: no segment is started, the check is not repeated")
line("C23", RX + "CHECK_TABLES_01.txt", "listed on two hosts: order 07")
line("C24", R, "REHEARSE_WAIT ALL_PASS 13 of 13")
line("C25", R, "WCASE PASS G-5 the real run_241.sh made its folders")
line("C26", G + "cl1123_zero/records/TEST_QUEUE_PC_05.txt", "TEST_QUEUE_PC ALL_PASS 16 of 16")
line("C27", G + "cl1132_ordercert/records/TEST_HOST_CHECK_PC_03.txt", "TEST_HOST_CHECK_PC ALL_PASS 17 of 17")
line("C28", R, "REF_OK seed 06 actions 11603")
line("C29", R, "INPUTS_OK shards 5858")
digest("C30", X + "ACCEPTANCE_PLAN_CL1138_G_20261214.md")
line("C31", G + "mtr_133_gap_20261211/records/PRE_RUN_SHA_20261211.txt", "ACCEPTANCE_PLAN_CL1138_G_20261214.md")
digest("C32", X + "estimate_queue.py")
line("C33", RX + "CHECK_TABLES_01.txt", "TABLES PASS")
line("C34", G + "cl1123_zero/records/ssh139_06_start.txt", "ZQ_WAIT the 80 shared rows (running)")
line("C35", G + "cl1123_zero/records/ssh133_05_start.txt", "ZQ_WAIT the 80 shared rows (running)")
line("C36", G + "cl1123_zero/records/ssh133_01_precheck.txt", "6702 MiB")
free = re.search(r"^(\d{12,}) /home$", (T5 / R).read_text(encoding="utf-8"), re.M).group(1)
line("C37", R, free + " /home")
line("C38", RX + "ESTIMATE_01.txt", "FORWARDS twin per seed 148468 (one action per call)")
line("C39", RX + "ESTIMATE_01.txt", "SINGLE_ACTION_SPEED 133 32.7 actions/s (08 certificate part B); 139 28.78 (07 certificate), 15.54")
line("C40", RX + "ESTIMATE_01.txt", "TWIN_HOURS per seed 1.26 at 32.7/s, 1.43 at 28.78/s, 2.65 at 15.54/s")
line("C41", RX + "ESTIMATE_01.txt", "CHECK_MINUTES before each twin 5.9 to 12.4")
line("C42", RX + "ESTIMATE_01.txt", "ORDER_LEDGER_MINUTES per seed 3 to 23 (5858 calls; not measured yet)")
digest("C43", G + "cl1118_inputs/copies/241__s06_certificate__MERGE.json")
A = G + "label_free_throughput_20261206/womd/gpu0_a0016_20261209/"
line("C44", A + "MTR06_CERT_REPLAY_133_RESULT_20261210.txt", "BENCH_START 2026-12-10T07:22:41")
line("C45", A + "MTR06_CERT_TAIL_133_LAUNCH_VERIFY_20261210.txt", "2026-12-10T15:36:02+08:00")
line("C46", G + "mtr_133_gap_20261211/SUPP13_CORUN_RECORD_20261211.md", "07 证书在 139 上从 12-10 18:03:41 起跑")
digest("C47", G + "cl1118_inputs/copies/139__s08_certificate_A__RUN_IDENTITY.json")
digest("C48", G + "cl1118_inputs/copies/133__s08_certificate_B__RUN_IDENTITY.json")
line("C49", G + "cl1123_zero/records/ssh133_01_precheck.txt", "2026-12-13 11:56:00 ZERO_N2_COMPLETE")
line("C50", G + "cl1123_zero/records/ssh139_04_install_read.txt", "ValueError: Path or digest differs from binding")
line("C51", RX + "ssh139_05_links_try2.txt", "PREFLIGHT_OK seed 20261006")
line("C52", G + "cl1123_zero/records/TEST_QUEUE_PC_04.txt", "TEST_QUEUE_PC FAIL 14 of 16")
line("C53", RX + "DENY_SCAN_01.txt", "PLAIN zero_share.py 162 shutdown")
body = Path(sys.argv[1]).read_text(encoding="utf-8")
body = re.sub(r"@S:([^@]+)@", lambda m: sha(X + m.group(1)), body).replace("@FREE@", "{:,}".format(int(free)))
cn = {"order: formal ledger with its check": "正式顺序账本（含核对）", "order: certificate twin with its check": "证书孪生（含核对）", "zero arms V and R, 8 segments": "零幅 V、R，八段", "order: formal ledger and twin with their checks": "正式顺序账本与孪生（含核对）",
      "K, keys to tags": "K（键与标签）", "139 or 133": "139 或 133，领走时定", "139 and 133": "139 与 133，逐段领", "no card (CPU)": "不用卡（CPU）", "not estimated": "未估"}
rows = []
for x in (T5 / (X + "QUEUE_TABLE_CL1138_20261214.tsv")).read_text().splitlines()[1:]:
    v = [cn.get(y, y) for y in x.split("\t")[:6]]
    v[3] = v[3].replace(" or ", " 或 ").replace(" and ", " 与 ")
    for k in (4, 5):
        a = v[k].split(" - ")
        v[k] = a[0] if len(a) == 1 or a[0] == a[1] else a[0] + " 至 " + a[1]
    if v[1].startswith("K"):
        v[4] = "已开始（CPU）"
    rows.append("| %s | %s | %s | %s | %s | %s [C32] |" % (v[0], v[1], v[2] + "，" + v[3], v[4], v[5], "") if False else "| %s | %s | %s，%s | %s | %s [C54] |" % (v[0], v[1], v[2], v[3], v[4], v[5]))
digest("C54", X + "QUEUE_TABLE_CL1138_20261214.tsv")
body = body.replace("@QUEUE@", "\n".join(rows))
assert "@" not in body, re.findall(r"@[^ ]{0,20}", body)
used = set(re.findall(r"\[(C\d\d)\]", body))
have = {c.split(" ")[0] for c in claims}
assert used == have, (sorted(used - have), sorted(have - used))
claims.append("N01 | nocode | 执行方的做法说明、安排、建议、请求，没有做的事，以及已有记录里没有找到的事")
Path(sys.argv[2]).write_bytes((body.rstrip() + "\n\n```claims\n" + "\n".join(claims) + "\n```\n").encode("utf-8"))
print(hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest(), sys.argv[2])
