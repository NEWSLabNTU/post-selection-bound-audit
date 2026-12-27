"""CL1191 sections 1 and 2: the changed programs out of the installed ones, with the full diffs. usage: python -I -B make_files.py"""
import difflib, hashlib
from pathlib import Path
E = Path(".."); D = []
def change(src, new, pairs):
    old = s = src.read_bytes().decode("utf-8"); assert "\r" not in s
    for a, b, n in pairs:
        assert s.count(a) == n, (new, s.count(a), a); s = s.replace(a, b)
    Path(new).write_bytes(s.encode("utf-8")); D.extend(difflib.unified_diff(old.splitlines(1), s.splitlines(1), src.name, new, n=0))
change(E / "cl1138_gpu1/s08_build_01/pkg_241_s08/wait_241_s08.py", "wait_241_s08_r2.py", [
 ('"""CL1154 section 2: waits', '"""CL1191 section 2: wait_241_s08.py with ONE change, in run06(): an end line of seed 06 counts only when it stands after the last "ZQ_START" of that log\n(the log still holds "RUN_241_END rc 4" of 07:21 on 12-14; the run went on in the same log). Lies outside the package of seed 08, whose files stay as they are.\nCL1154 section 2: waits', 1),
 ('usage: /usr/bin/python3 -I -B wait_241_s08.py          (in tmux, by arm_241_s08.sh)', 'usage: /usr/bin/python3 -I -B wait_241_s08_r2.py       (in tmux, by wait_rounds_s08.sh)', 1),
 ('        end = [x.split(" ")[2] for x in text.splitlines() if x.startswith("RUN_241_END rc ")]\n',
  '        rows = text.splitlines()\n        last = max([k for k, x in enumerate(rows) if " ZQ_START " in x] or [0])\n        end = [x.split(" ")[2] for x in rows[last:] if x.startswith("RUN_241_END rc ")]\n', 1)])
W = "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08_wait_r2"
Path("wait_rounds_s08.sh").write_bytes(('''# CL1191 section 2 point 3, in tmux on 241: the waiter of seed 08 for 8 h a round, three rounds at most; only exit 5 (limit reached, nothing was started) brings another round
for n in 1 2 3; do echo "$(date +%Y-%m-%dT%H:%M:%S%z) W_ROUND $n of 3"; /usr/bin/python3 -I -B ''' + W + '''/wait_241_s08_r2.py; rc=$?; [ $rc = 5 ] || break; done
echo "$(date +%Y-%m-%dT%H:%M:%S%z) W_ROUNDS_END round $n rc $rc"
''').encode())
change(E / "cl1172_r_full/install4/arm_241_s08_r4.sh", "arm_241_s08_r5.sh", [
 ('"/usr/bin/python3 -I -B wait_241_s08.py 2>&1 | tee $R/wait.log"', '"bash ' + W + '/wait_rounds_s08.sh 2>&1 | tee $R/wait.log"', 1)])
change(E / "cl1190_run/waiters_241.py", "waiters_241_r2.py", [
 ("pad3_s0.py (pad_s0.py unchanged) once on GPU0.\nusage: /usr/bin/python3 -I -B waiters_241.py ", "pad3_s0.py (pad_s0.py unchanged) once on GPU0.\n           CL1191: into pos06/pad3, the folder of the old waiter; whoever makes it first does the measurement, the other one ends.\nusage: /usr/bin/python3 -I -B waiters_241_r2.py ", 1),
 ('    (P / "pad4").mkdir()\n', '    try:\n        (P / "pad3").mkdir()\n    except FileExistsError:\n        say("W4_LEFT pos06/pad3 exists: the old waiter started the measurement first; nothing is started here")\n        return 0\n', 1),
 ('work=str(P / "pad4")', 'work=str(P / "pad3")', 1), ('open(P / "pad4/pad.log"', 'open(P / "pad3/pad.log"', 1), ('str(P / "pad4/S0.txt")', 'str(P / "pad3/S0.txt")', 1)])
Path("DIFF_WAITERS.txt").write_bytes("".join(D).encode("utf-8"))
for p in ("wait_241_s08_r2.py", "wait_rounds_s08.sh", "arm_241_s08_r5.sh", "waiters_241_r2.py", "DIFF_WAITERS.txt"): print(hashlib.sha256(Path(p).read_bytes()).hexdigest(), p)
