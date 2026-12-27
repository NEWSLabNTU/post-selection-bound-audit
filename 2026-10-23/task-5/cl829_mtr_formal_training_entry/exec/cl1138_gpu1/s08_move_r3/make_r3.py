"""CL1190 section 4: the time of a segment of seed 06 is the time of its computing steps, not the time from claim to claim. The formula, the speeds of 133 and 139, the remaining rows, A, O and the choice of the slowest stay.
usage: python -I -B make_r3.py"""
import difflib, hashlib
from pathlib import Path
S = Path("../s08_move_r2"); D = []
def change(name, pairs, new=None):
    s = old = (S / name).read_bytes().decode("utf-8")
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    Path(new or name).write_bytes(s.encode("utf-8"))
    if not name.startswith("test"): D.extend(difflib.unified_diff(old.splitlines(1), s.splitlines(1), "s08_move_r2/" + name, "s08_move_r3/" + name, n=0))
change("read_move_241.sh", [("[ -f $R/s08/wait.log ]", """for w in "" _gpu0 _gpu1b; do D=$R/run_s06$w; [ -f $D/queue.log ] || continue
  grep -E ' ZQ_(STEP|STEP_END) 06_seg_[0-9]+_[0-9]+ ' $D/queue.log | cut -c1-110 | sed "s#^#STEP06 run_s06$w #"; grep -E ' ZQ_ROW_DONE zero 06 ' $D/queue.log | sed 's/^/DONE06 /'
  for l in $D/logs/06_seg_[0-9]*_[0-9][0-9].log; do case "$l" in *hostcheck*) ;; *) [ -f "$l" ] && grep '^NOISE_END ' "$l" | tail -n 1 | sed "s#^#NEND06 run_s06$w $(basename "$l") #" ;; esac; done; done
[ -f $R/s08/wait.log ]""")])
change("move_count.py", [
 ("measured on 241: passes / seconds from its claim to the next claim, checks and waiting included", "measured on 241: passes / seconds of its computing steps (CL1190: program start to program end;\n        a segment computed in several goes: all its goes added, passes and seconds; pauses, checks and the next start are not in it)"),
 ("the times of a segment are read in the log of the folder that computed it.", "the steps of a segment are read in the log of the folder that computed it."),
 ("import re\nimport sys", "import json\nimport re\nimport sys"),
 ("def speed(read):", '''def computed(read):
    """CL1190: segment of seed 06 -> [passes, seconds] over all its finished computing steps; only segments with the mark ZQ_ROW_DONE. A step without a NOISE_END receipt adds its seconds and no passes."""
    rows, begun, out = {}, {}, {}
    for x in read["NEND06"]:
        folder, log, _, doc = x.split(" ", 3)
        rows[folder, log] = sum(json.loads(doc)["rows"].values())
    for x in read["STEP06"]:
        w = x.split(" ")
        if w[2] == "ZQ_STEP":
            begun[w[0], w[3]] = (ts(w[1]), w[5])
        elif (w[0], w[3]) in begun:
            t, log = begun.pop((w[0], w[3]))
            d = out.setdefault("%d %d" % tuple(int(v) for v in w[3].split("_")[2:]), [0, 0.0])
            d[0] += rows.get((w[0], log), 0)
            d[1] += ts(w[1]) - t
    done = {x.split(" zero 06 ")[1].strip() for x in read["DONE06"]}
    return {g: d for g, d in out.items() if g in done and d[0] and d[1] > 0}


def speed(read):'''),
 ('"ZQ_gpu1b", "SHARE_ROW"', '"ZQ_gpu1b", "STEP06", "NEND06", "DONE06", "SHARE_ROW"'),
 ('    here = {r[8:]: ZERO[r[8:]] / x for r, x in s.items() if r.startswith("zero 06 ")}\n', '    here = {g: p / x for g, (p, x) in computed(r241).items()}\n')])
change("drive_s08.py", [
 ("  move  once 241 wrote S08_CHECK_PASS and waits for rows: move_s08.py,", "  move  once 241 wrote S08_CHECK_PASS and waits for rows, and all eight segments of seed 06 are marked as done on 241 (CL1190): move_s08.py,"),
 ('''            return "MOVE", run[-1], 0
''', '''            n = len({x.split(" zero 06 ")[1].strip() for x in line("DONE06")})
            return ("MOVE", run[-1], 0) if n == 8 else ("WAIT", "seed 08 waits for its rows, %d of 8 segments of seed 06 are done on 241" % n, 300)
''')])
# the worlds of the tests get the steps, the receipts and the marks of a real run; a segment's step fills the whole time between two claims, as before
STEPS = '''

def steps(x, d, k, g, parts, done=True):
    """parts: (start, end, passes) of each computing step of segment g in the folder d"""
    (x / d / "logs").mkdir(exist_ok=True)
    out, name = [], "06_seg_%04d_%04d" % tuple(int(v) for v in g.split(" "))
    for i, (a, b, n) in enumerate(parts, 1):
        out += ["%s ZQ_STEP %s_hostcheck log %s_hostcheck_01.log" % (stamp(a), name, name), "%s ZQ_STEP %s log %s_%02d.log" % (stamp(a), name, name, i), "%s ZQ_STEP_END %s rc 0 NOISE_END {..." % (stamp(b), name)]
        (x / d / "logs" / ("%s_%02d.log" % (name, i))).write_text("NOISE_START {}\\nNOISE_END " + json.dumps({"amplitude_m": 0.0, "rows": {"n1": n // 2, "n2": n - n // 2}, "stop_reason": "range done"}) + "\\n")
    return out + (["%s ZQ_ROW_DONE zero 06 %s" % (stamp(parts[-1][1]), g)] if done else [])


def world('''
change("test_move_pc_r2.py", [("\n\ndef world(", STEPS), ('        t += 4800 if k == 0 else M.ZERO[r[8:]] / (rate241 if k != 3 else rate241 * .98)\n', '        t0 = t\n        t += 4800 if k == 0 else M.ZERO[r[8:]] / (rate241 if k != 3 else rate241 * .98)\n        log += steps(x, "run_s06", k, r[8:], [(t0, t, M.ZERO[r[8:]])]) if k else []\n')], "test_move_pc_r3.py")
change("test_lanes_pc.py", [("test_move_pc_r2.py\").read_text", "test_move_pc_r3.py\").read_text"), ('"__file__": str(H / "test_move_pc_r2.py")', '"__file__": str(H / "test_move_pc_r3.py")'),
 ('            t += M.ZERO[s] / v\n', '            log += ns["steps"](x, d, k, s, [(t, t + M.ZERO[s] / v, M.ZERO[s])])\n            t += M.ZERO[s] / v\n'),
 ('done = old + [on, "ZQ RUN_241_END rc 0 x", w0]\n', 'done = old + [on, "ZQ RUN_241_END rc 0 x", w0]\nmarks = ["DONE06 t ZQ_ROW_DONE zero 06 " + g for g in M.SEG]\ncase("seven segments of 06 done: the move waits, at the eighth it starts", d(T + 9100, *done, *marks[:7], *run("S08_CHECK_PASS"))[0] == "WAIT" and d(T + 9100, *done, *marks, *run("S08_CHECK_PASS"))[0] == "MOVE")\n'),
 ('d(T + 9100, *done, *run("ZQ_START", "S08_CHECK_PASS", "S08_WAITS_FOR_ROWS"))[0] == "MOVE"', 'd(T + 9100, *done, *marks, *run("ZQ_START", "S08_CHECK_PASS", "S08_WAITS_FOR_ROWS"))[0] == "MOVE"')], "test_lanes_pc_r3.py")
Path("DIFF_R2_R3.txt").write_bytes("".join(D).encode("utf-8"))
for p in ("read_move_241.sh", "move_count.py", "drive_s08.py", "DIFF_R2_R3.txt", "move_s08.py"): print(hashlib.sha256(Path(p).read_bytes()).hexdigest(), p)
