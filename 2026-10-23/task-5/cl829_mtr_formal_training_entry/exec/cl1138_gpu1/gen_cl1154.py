"""Fills the CL1154 delivery with its claims block (line claims are looked up by their text, digests are taken from the files).   usage: python -I -B gen_cl1154.py BODY OUT"""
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


R, M, Z = X + "records/", X + "s08_move/", E + "cl1123_zero/"
digest("C01", "cl1154_ruling_mtr_womd_s08_extra_check_and_move_plan/RULING_CL1154_MTR_WOMD_S08_EXTRA_CHECK_AND_MOVE_PLAN.md")
digest("C02", X + "ACCEPTANCE_PLAN_CL1154_20261214.md")
line("C03", X + "s08_extra139/extra_cert32.py", "waits until the claim table shows who owns")
line("C04", R + "ssh139_06_extra_install.txt", "099ad915d0c06f06f05d7da0b75d0482a80077852492ac1f8c1d7aa8047a6300  cert_check.py")
line("C05", X + "s08_extra139/extra_cert32.py", "the card: Queue.card() of zero_queue.py unchanged (two readings 5 s apart with >= 12288 MiB, the same space floor), and then the queue of 139 must be")
line("C06", X + "s08_extra139/arm_extra_139.sh", "D=$W/thsxw_mtr_womd08_139_ordercert_20261214/extra_cert32_139_cl1154")
line("C07", R + "TEST_EXTRA_PC_01.txt", "computes, 32 of 32 bitwise, the queue's folder is unchanged")
line("C08", R + "TEST_EXTRA_PC_01.txt", "CASE PASS one bit of one action differs: EXTRA_FAILED, exit 4")
line("C09", R + "ssh139_06_extra_install.txt", "EXTRA_WAIT nobody has claimed order__08")
line("C10", R + "ssh139_06_extra_install.txt", "EXTRA_START pid 2361436 limit_s 172800")
line("C11", R + "TEST_EXTRA_PC_01.txt", "TEST_EXTRA_PC ALL_PASS 10 of 10")
line("C12", R + "SSH_TOOL_139.txt", "SSH_TOOL C:")
line("C13", R + "SSH_TOOL_139.txt", "SSH_SHA256 53fac9844bd491c05c5c9e118e0b9744f3478bf0b0c05af5a59eb388f5fe5c4d")
line("C14", R + "SSH_TOOL_139.txt", "SSH_CALL ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.139")
line("C15", M + "fetch_refs.py", "every shard compared with the PC's own formal ledger of seed 08")
line("C16", X + "s08_build_01/send_3_prepare.sh", "one detached CPU job at nice 19: rehearsal of the waiter with a stand-in program, links")
line("C17", X + "s08_build_01/arm_241_s08.sh", "grep -q '^PREFLIGHT_OK seed 20261008'")
line("C18", M + "wait_241_s08.py", "the run of seed 06 is over: run_s06/queue.log has the line")
line("C19", R + "REHEARSE_WAIT_S08_PC_01.txt", "WCASE PASS seed 06 ended with rc 4: refused at once")
line("C20", R + "TEST_S08_RUN_PC_02.txt", "the run ends before it looks at any row list, nothing is computed")
line("C21", M + "build_s08_r2.py", "10_800")
line("C22", M + "move_s08.py", "reads, counts with the formula, reserves on 139, sends the rows to 241")
line("C23", M + "s08_run.py", "before every segment the receipt of step 1 is held against this card and the environment again")
line("C24", M + "move_count.py", "N = the largest n in 1..f with   A + Z(n)/u  <=  (W - Z(n))/(v133 + v139) + O*k/2")
line("C25", R + "TEST_MOVE_PC_02.txt", "CASE PASS 20000 random states: the end with the formula's number is never later than without moving")
line("C26", R + "TEST_MOVE_PC_02.txt", "CASE PASS count is 0 (slow241)")
line("C27", M + "move_count.py", "gives 0 too, with the reason")
line("C28", R + "EXAMPLE_COUNT_01.txt", "EXAMPLE all cards alone: 06 ends 11:18, the 80 rows 14:31 ; v 670 + 624, u 557 passes/s -> N = 8")
line("C29", R + "EXAMPLE_COUNT_01.txt", "EXAMPLE others on the cards: 06 ends 15:51, the 80 rows 17:36 ; v 535 + 300, u 301 passes/s -> N = 7")
line("C30", R + "EXAMPLE_COUNT_01.txt", "both order rows taken ; v 670 + 624, u 301 passes/s -> N = 2")
line("C31", R + "TEST_MOVE_PC_02.txt", "CASE PASS 133 takes the last row between the count and the reservation: passed over, 241 gets other free rows only")
line("C32", R + "TEST_MOVE_PC_02.txt", "CASE PASS 133 takes every free row of 08 first: 241 obtains none, the run on 241 ends and starts nothing")
line("C33", R + "TEST_MOVE_PC_02.txt", "CASE PASS 20 times: 133, 139 and 241 at the same table at the same moment")
line("C34", R + "TEST_MOVE_PC_02.txt", "asked again with the same token, the same rows, no row too many")
line("C35", R + "TEST_MOVE_PC_02.txt", "CASE PASS 241 cannot be reached after the reservation: exit 6, nothing is given back; called again: the same rows")
line("C36", R + "TEST_MOVE_PC_02.txt", "CASE PASS the wait on 241 ran out: the reserved row is given back (renamed, kept)")
line("C37", R + "TEST_MOVE_PC_02.txt", "TEST_MOVE_PC ALL_PASS 24 of 24")
line("C38", R + "TEST_S08_RUN_PC_02.txt", "TEST_S08_RUN_PC ALL_PASS 9 of 9")
line("C39", R + "REHEARSE_WAIT_S08_PC_01.txt", "REHEARSE_WAIT_S08 ALL_PASS 9 of 9")
line("C40", R + "TEST_FETCH_PC_01.txt", "TEST_FETCH_PC ALL_PASS 6 of 6")
line("C41", R + "READ_ONCE_01.txt", "seed 06 on 241 has no end mark with rc 0")
line("C42", R + "ssh241_10_s08_entry.txt", "ENTRY evo_nas_s08_a0004 holds the files bound for 08 True")
line("C43", R + "ssh241_10_s08_entry.txt", "SAME_AS_06 08")
line("C44", X + "s08_build_01/MOVE_CONF.json", "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal")
line("C45", R + "SSH_TOOL_139.txt", "SSH_LOG_PY_SHA256 a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2")
line("C46", X + "nas_copy/nas_copy.py", "on a host that never held these bytes: every file of <name>.copying is read whole and compared")
line("C47", R + "TEST_NAS_COPY_PC_01.txt", "called again it keeps the three complete files, writes the rest, the read-back passes")
line("C48", X + "nas_copy/make_lists.py", "NAS_LIST_S06.json: 8 zero segments, order ledger, twin")
line("C49", X + "nas_copy/nas_copy.py", "FLOOR = 500_000_000_000")
line("C50", R + "TEST_NAS_COPY_PC_01.txt", "TEST_NAS_COPY_PC ALL_PASS 11 of 11")
line("C51", M + "edit_test_move_r2.py", "had so much work left that one row does fit by hand")
line("C52", R + "ESTIMATE_01.txt", "zero arms V and R, 8 segments ; 241 ; GPU1 GPU-3eb3c46a ; 12-14 08:14 - 12-14 10:11 ; 12-14 11:18 - 12-14 15:51")
body, k = Path(sys.argv[1]).read_text(encoding="utf-8"), [60]


def full(m):
    k[0] += 1
    digest("C%02d" % k[0], X + m.group(1))
    return "%s [C%02d]" % (sha(X + m.group(1)), k[0])


body = re.sub(r"@S:([^@]+)@", full, body)
used, have = set(re.findall(r"\[(C\d\d)\]", body)), {c.split(" ")[0] for c in claims}
assert used == have, (sorted(used - have), sorted(have - used))
claims.append("N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断")
Path(sys.argv[2]).write_bytes((body.rstrip() + "\n\n```claims\n" + "\n".join(claims) + "\n```\n").encode("utf-8"))
print(hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest(), sys.argv[2])
