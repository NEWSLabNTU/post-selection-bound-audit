"""Fills the CL1172 report with its claims block.   usage: python -I -B gen.py BODY OUT"""
import sys
from pathlib import Path
H = Path("D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1138_gpu1")
src = (H / "gen_cl1154.py").read_text(encoding="utf-8")
exec(compile(src[:src.index('digest("C01"')], "helpers", "exec"))
N, P, L = E + "cl1172_r_full/", E + "cl1172_pos06/", "cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt"
SP = E + "cl1172_pad/records/SUM_PAD_01.txt"
V = E + "cl1182_run/records/"
digest("C01", "cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241/APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md")
line("C02", P + "records/RESERVE_139_01.txt", "RESERVED_ALL_EIGHT after: 48 claims")
line("C03", V + "START_ROWS_01.txt", "MULTI 0")
line("C04", V + "START_ROWS_01.txt", "ZQ_STEP_END hostcheck_06__amp3_3p0m__seg_0000_0750 rc 0 HOST_CHECK PASS")
for c, h in (("C05", "241_06"), ("C06", "241_08"), ("C07", "139"), ("C08", "133")):
    line(c, V + "INSTALL_%s.txt" % h, "INSTALL_OK " + h)
line("C09", V + "RESUME_241.txt", "ZQ_CLAIMED 1 zero 06 750 1500")
line("C10", V + "LOOK_241_01.txt", "05:26:43")
line("C11", V + "LOOK_241_01.txt", "5.52 per s, end then 12-14 20:00")
line("C12", V + "LOOK_241_01.txt", "4.42 per s, end then 12-14 21:34")
line("C13", V + "LOOK_241_01.txt", "4.64 per s, end then 12-14 21:11")
line("C14", V + "LOOK_POS_01.txt", "05:42:07")
line("C15", V + "LOOK_241_01.txt", "2026-12-14T13:41:55+0800")
for c, v in (("C16", "660 139 300 241 182"), ("C17", "600 139 300 241 182"), ("C18", "660 139 300 241 150")):
    line(c, V + "PLAN_R5_01.txt", "PLAN_R5 133 %s rows/s" % v)
tail = src[src.index("body, k = Path("):].replace('read_text(encoding="utf-8"), [60]', 'read_text(encoding="utf-8"), [60]').replace("X + m.group(1)", "E + m.group(1)")
exec(compile(tail, "tail", "exec"))
