"""Fills the time update with its claims block.   usage: python -I -B gen_time80.py BODY OUT"""
import re
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
src = (H / "gen_cl1154.py").read_text(encoding="utf-8")
exec(compile(src[:src.index('digest("C01"')], "helpers", "exec"))
G = E + "mtr_133_gap_20261211/records/"
P, L, S, T = G + "PROJECTION_SHARE_04.txt", G + "ssh139_96_load.txt", R + "SHIFT_0708_01.txt", R + "ESTIMATE_01.txt"
line("C01", G + "ssh139_95_share_015.txt", "SQ_COMPUTED own 06 reg_0p1m seg_0000_0750 loop_seconds: 3651.98")
line("C02", P, "CASE they leave now: own rows of 139 end 12-14 12:03; shared rows taken by 139 from now on 10 of 47; 80 rows end 12-14 16:20")
line("C03", P, "CASE they leave at 08:00: own rows of 139 end 12-14 13:55; shared rows taken by 139 from now on 8 of 47; 80 rows end 12-14 17:18")
line("C04", P, "CASE the other programs stay: own rows of 139 end 12-14 17:39; shared rows taken by 139 from now on 2 of 47; 80 rows end 12-14 19:02")
line("C05", T, "every planned noise item ends 12-14 14:31 to 12-14 17:36")
line("C06", P, "SPEED 139 from written bytes: 01:30 to 02:00 384 rows/s, 02:30 to 03:10 310 rows/s")
line("C07", P, "alone on 12-12 512.6 rows/s")
line("C08", L, "01:19:30 CarlaUE4-Linux-  5605 MiB")
line("C09", L, "01:16:24 python  9316 MiB")
line("C10", L, "thsxw    2434853  19 18.2")
line("C11", L, "172")
line("C12", P, "SPEED 133 curves 638.6 rows/s from 24 segments")
line("C13", G + "ssh139_95_share_015.txt", "CLAIM_TABLE 33 of 80, by 139 0, by 133 33")
line("C14", T, "QUEUE 07 ; order: formal ledger and twin with their checks")
line("C15", S, "QUEUE 07 ; order: formal ledger and twin with their checks")
line("C16", T, "QUEUE 07 ; zero arms V and R, 8 segments")
line("C17", S, "QUEUE 07 ; zero arms V and R, 8 segments")
line("C18", G + "ssh139_95_share_015.txt", "FLAGGED 0")
line("C19", G + "ssh133_95_share_015.txt", "FLAGGED 0")
ends = [re.search(r"ends (\S+) (\S+) to (\S+) (\S+)", x).groups() for x in (T5 / S).read_text(encoding="utf-8").splitlines() if x.startswith("QUEUE 07")]
show = lambda a: "%s %s 至 %s" % (a[0], a[1], a[3] if a[2] == a[0] else a[2] + " " + a[3])
tail = src[src.index("body, k = Path("):].replace('read_text(encoding="utf-8"), [60]', 'read_text(encoding="utf-8").replace("@O@", show(ends[0])).replace("@Z@", show(ends[1])), [60]')
exec(compile(tail, "tail", "exec"))
