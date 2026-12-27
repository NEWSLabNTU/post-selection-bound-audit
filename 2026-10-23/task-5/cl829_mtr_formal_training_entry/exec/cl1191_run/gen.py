"""Fills the CL1191 report with its claims block.   usage: python -I -B gen.py BODY OUT"""
import sys
from pathlib import Path
H = Path("D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1138_gpu1")
src = (H / "gen_cl1154.py").read_text(encoding="utf-8")
exec(compile(src[:src.index('digest("C01"')], "helpers", "exec"))
A = E + "cl1191_run/"; V = A + "records/"; B = E + "cl1190_run/records/"; G = A + "lane/"
digest("C01", "cl1191_ruling_mtr_womd_241_server_side_pad_and_s08_arming/RULING_CL1191_R2_MTR_WOMD_241_SERVER_SIDE_PAD_AND_S08_ARMING.md")
digest("C02", "cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count/RULING_CL1190_MTR_WOMD_241_GPU0_ZERO_ROWS_AND_S08_COUNT.md")
rep, est, lane = V + "REP_241_01.txt", V + "ESTIMATE_GPU0_01.txt", V + "TEST_LANE_02.txt"
def est_line(tag, t, mode, tail):      # one line of the estimate: both the start and the end of it
    for n, x in enumerate((T5 / est).read_text(encoding="utf-8").splitlines(), 1):
        if x.startswith("EST check of 08 passed " + t) and mode in x:
            assert x.endswith(tail), x; claims.append('%s | line | %s | %d | contains "all zero rows %s"' % (tag, W(est), n, tail)); return
    raise SystemExit(tag)
L = [("C03", V + "SEND_S08_01.txt", "2026-12-14T15:11:29+0800 W_ARMED pid 2292908 limit_s 28800"), ("C04", V + "SEND_PAD_01.txt", "2026-12-14T15:11:46+0800 W4_START"), ("C05", V + "ARM_133_01.txt", "2026-12-14T15:31:32+0800 M3_START 241-s08-1"),
 ("C06", rep, "2026-12-14T17:34:53+0800 PQ_ROWS_DONE 8"), ("C07", rep, "2026-12-14T17:35:10+0800 G0_STARTED 241g0 again"), ("C08", A + "wait_241_s08_r2.py", "for x in rows[last:] if x.startswith("), ("C09", V + "SEND_S08_01.txt", "refused: seed 06 ended with rc 4"),
 ("C10", V + "SEND_S08_01.txt", "seed 06 is not over (running) {"), ("C11", V + "TEST_WAIT08_01.txt", "TEST_WAIT08_PC 13 of 13"), ("C12", A + "wait_rounds_s08.sh", "only exit 5 (limit reached, nothing was started) brings another round"), ("C13", A + "waiters_241_r2.py", "W4_LEFT pos06/pad3 exists"),
 ("C14", V + "TEST_WAITERS_R2_02.txt", "TEST_WAITERS_PC 18 of 18"), ("C15", V + "TEST_WAITERS_R2_02.txt", "CASE PASS the new waiter was first: the old one then ends at its mkdir; one measurement in all"), ("C16", rep, "W4_WAIT zero rows on GPU0"),
 ("C17", G + "share_241.py", "every minute the reading of read_move_241.sh goes to the NAS folder")]
for x in L: line(*x)
digest("C18", G + "move_s08.py"); digest("C19", G + "move_count.py"); digest("C20", G + "reserve_rows.py")
P = V + "PLACE_133_01.txt"
L = [("C21", lane, "TEST_LANE_PC 25 of 25"), ("C22", G + "move_133.py", "if self.changes < 2 or age > self.fresh_s"), ("C23", P, "DRY_READ_139 table fits True rows 18"), ("C24", P, "DRY_COUNT 0 seed 06 on 241 has no end mark with rc 0"),
 ("C25", P, "DRY_RECEIPT ROWS_PLACED a19ccd532ba1545e2b1c55bc40180ff3230dd9ddc14a65728d777634686dfc93"), ("C26", lane, "CASE PASS 241 itself does not place a list in the last 5 min of its wait"), ("C27", B + "w_241_1214_1748.txt", "83220 of 148468 actions, last 25 min 5.12 per s, end 12-14 21:20"),
 ("C28", V + "SEND_LAST_01.txt", "2026-12-14T17:51:41+0800 LR_START"), ("C29", V + "TEST_LAST_ROW_01.txt", "CASE PASS the main queue is alive and takes the row: nothing is started"), ("C30", V + "TEST_LAST_ROW_01.txt", "TEST_LAST_ROW_PC 12 of 12"),
 ("C31", V + "OWN80_01.txt", "OWN 241 has 8 rows, all of 06 amp3_3p0m: True"), ("C32", V + "OWN80_01.txt", "OWN 133 claimed 53, computed 52"), ("C33", V + "OWN80_01.txt", "OWN free rows: {'08__amp1_0p3m': 3, '08__amp2_1p0m': 8, '08__amp3_3p0m': 8}"),
 ("C34", V + "OWN80_01.txt", "OWN table 80 rows, 80 different ; claimed 61, 61 different"), ("C35", V + "OWN80_01.txt", "host checks passed 8, the same eight rows as claimed True"), ("C36", B + "w_241_1214_1748.txt", "CAUSE seg_0750_1500 FOUND"),
 ("C37", H.as_posix().split("task-5/")[1] + "/s08_move_r3/move_count.py", "only segments with the mark ZQ_ROW_DONE"), ("C38", B + "TEST_STEPS_02.txt", "TEST_STEPS_PC 5 of 5"), ("C39", est, "EST speeds: 133 mean 639")]
for x in L: line(*x)
K = ("GPU1 alone", "same N", "sum of both")
for t, a in (("C40", ("12-14 22:15", K[0], "12-15 03:25")), ("C41", ("12-14 22:15", K[1], "12-15 03:25")), ("C42", ("12-14 22:15", K[2], "12-15 02:30")), ("C43", ("12-14 23:15", K[0], "12-15 03:25")), ("C44", ("12-14 23:15", K[2], "12-15 02:37")), ("C45", ("12-15 00:30", K[0], "12-15 03:25")), ("C46", ("12-15 00:30", K[2], "12-15 03:25"))): est_line(t, *a)
line("C47", B + "w_241_1214_1748.txt", "since 14:20 4.16 per s, end 12-14 22:09"); line("C48", lane, "CASE PASS the quick stand-in of the reading gives the very lines of read_move_241.sh")
tail = src[src.index("body, k = Path("):].replace("X + m.group(1)", "E + m.group(1)")
exec(compile(tail, "tail", "exec"))
