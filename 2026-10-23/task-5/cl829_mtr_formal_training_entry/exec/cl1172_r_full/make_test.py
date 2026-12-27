"""test_zero_r2_pc.py = the test of CL1123 (cl1123_zero/test_zero_pc.py) with the programs of this folder and the cases that CL1172 changes. usage: python -I -B make_test.py"""
from pathlib import Path
s = Path("../cl1123_zero/test_zero_pc.py").read_text(encoding="utf-8")
def put(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
put("import pc_world as W\nimport verify_zero_seg as V\n", "NEW = Path(__file__).resolve().parent\nsys.path.insert(0, str(NEW.parent / \"cl1123_zero\"))\nimport pc_world as W\nsys.path.insert(0, str(NEW))\nimport verify_zero_seg as V\nassert Path(V.__file__).parent == NEW\n")
put("W.build(ROOT)\n", "W.build(ROOT)\nshutil.copyfile(NEW / \"zero_share.py\", ROOT / \"tree/tools/zero_share.py\")   # the program of CL1172 in the place of the installed one\n")
a, b = s.index("# Z-3 must fail\n"), s.index("# Z-4 must fail\n")
s = s[:a] + '''# Z-3 under CL1172: V and Top-1 stop, the size of a difference is recorded
lines_r = [json.loads(x) for x in (seg / "R_WINDOWS.jsonl").read_text().splitlines()]
host = __import__("platform").node()
case("R_WINDOWS.jsonl: one line per window with N1 rows, rows of the last batch, flags, full batches equal to S0; host in the receipt; registered R passed",
     len(lines_r) == out["totals"]["R_windows"] and all(x["last_batch_rows"] == (x["rows"] % 128 or 128) and x["top1_same"] and not x["above_1e-4"] and x["pass"] and x["full_batches_max_64_m"] == 0.0 for x in lines_r)
     and out["hosts"] == [host] and out["R_registered"] == "PASS", lines_r[4])
case("the running check writes the same five fields for every window", all(x["R"]["last_batch_rows"] == y["last_batch_rows"] and x["R"]["max_six_m"] == y["max_six_m"] and x["R"]["above_1e-4"] == y["above_1e-4"] and x["R"]["above_1e-3"] == y["above_1e-3"]
     and x["R"]["top1_same"] == y["top1_same"] and x["R"]["max_prob"] == y["max_prob"] for x, y in zip([q for q in lines if "R" in q], lines_r)))
s2, rc, text = zero("run_top1", fault="top1")
case("Top-1 differs in the last batches: the run stops at that window with exit 4", rc == 4 and "ZERO_CHECK_FAILED" in text and '"stop_reason": "check failed: R Top-1"' in text and '"windows_this_process": 1,' in text, text)
s2, rc, text = zero("run_two_mm", fault="two_mm")
ok2, out2 = check(s2)
n_tail = sum(31 * len(i["meta"]["cand_ids"]) % 128 != 0 for i in items)
case("the last batches are 2 mm off in the six modes: the run goes on to the end (exit 0), every window is recorded as not passed, the segment is verified as NOT_PASSED",
     rc == 0 and "ZERO_CHECK_FAILED" not in text and '"range_complete": true' in text and ok2 and out2["R"]["windows_not_passed"] == n_tail == out2["totals"]["R_windows"] and out2["R_registered"] == "NOT_PASSED" and out2["R"]["max_full_batches_six_m"] == 0.0
     and '"r_windows_not_passed_this_process": %d' % n_tail in text, (out2["R"] if ok2 else out2))
mm = s2


def top1(a, s):
    a["top1"][50] = (int(a["top1"][50]) + 1) % 64


def two_mm(a, s):
    a["traj"][50, int(a["kept_ids"][50][3]), 7, 1] += 2e-3


def other_query(a, s):
    q = next(q for q in range(64) if q not in a["kept_ids"][50].tolist())
    a["traj"][50, q, 7, 1] += 2e-3


s2 = copy(seg, "top1")
rewrite(s2, "n1", 4, top1)
ok2, why = check(s2)
case("stored Top-1 of one row changed, trajectories within tolerance: the segment check fails", not ok2 and str(why).startswith("R: Top-1"), why)
s2 = copy(seg, "two_mm")
rewrite(s2, "n1", 4, two_mm)
ok2, out2 = check(s2)
case("one stored value 2e-3 m off in a returned mode: verified, that one window is not passed, R NOT_PASSED", ok2 and out2["R"]["windows_not_passed"] == 1 and out2["R_registered"] == "NOT_PASSED" and 1.9e-3 < out2["R"]["max_six_m"] < 2.1e-3, out2 if not ok2 else out2["R"])
s2 = copy(seg, "other_query")
rewrite(s2, "n1", 4, other_query)
ok2, out2 = check(s2)
case("one stored value 2e-3 m off in a query that is not returned: recorded, the window passes as registered", ok2 and out2["R"]["windows_not_passed"] == 0 and 1.9e-3 < out2["R"]["max_64_m"] < 2.1e-3 and out2["R_registered"] == "PASS", out2 if not ok2 else out2["R"])
s2 = copy(seg, "half_mm")
rewrite(s2, "n1", 4, lambda a, s: a["traj"][50, int(a["kept_ids"][50][3]), 7].__iadd__(5e-4))
ok2, out2 = check(s2)
case("0.5 mm in one row: passes, counted above 1e-4 m", ok2 and out2["R"]["windows_above_1e-4"] == 1 and out2["R"]["windows_not_passed"] == 0 and 4e-4 < out2["R"]["max_six_m"] < 6e-4, out2 if not ok2 else out2["R"])

''' + s[b:]
a, b = s.index("# the sum over the segments of a seed\n"), s.index('print("TEST_ZERO_PC"')
s = s[:a] + '''# the sums per seed and per host
import sum_zero_r2 as S
real = [S.load(seg), S.load(mm)]
case("a segment folder is read with its lines; the one with 2 mm is NOT_PASSED in the table", S.table(real[:1])[1]["R_registered"] == "PASS" and S.table(real[1:])[1]["R_registered"] == "NOT_PASSED" and S.table(real[1:])[1]["R_windows_not_passed"] == n_tail)
d = copy(seg, "lines_changed")
check(d)
p = d / "R_WINDOWS.jsonl"
p.write_text(p.read_text().replace('"above_1e-3": false', '"above_1e-3": true', 1))
try:
    S.load(d)
    refused = False
except SystemExit as exc:
    refused = "REFUSED" in str(exc)
case("a changed line of R_WINDOWS.jsonl is refused", refused)
base, lines0 = real[0][0], real[0][1]
part = lambda x, y, h, tot, rows: (dict(base, range=[x, y], hosts=[h], totals=dict(base["totals"], **tot)), rows)
none = dict(V_windows=0, V_windows_bitwise_equal=0, V_actions=0, R_rows=0, R_windows=0)
eight = [part(x, x + 750, "139" if x % 1500 else "133", none, []) for x in range(0, 5250, 750)] + [part(5250, 5858, "133", S.WANT, lines0 + real[1][1])]
done, t = S.table(eight)
case("eight segments of two hosts: complete, and not passed because of the windows of one segment", done and t["R_registered"] == "NOT_PASSED" and t["R_windows_not_passed"] == n_tail and t["windows_once_each"], t)
case("the windows are counted in one class of last-batch rows each", sum(v[0] for v in t["by_last_batch_rows"].values()) == len(lines0) * 2 and sum(v[1] for v in t["by_last_batch_rows"].values()) == n_tail, t["by_last_batch_rows"])
case("one segment missing, or one twice: not complete", not S.table(eight[1:])[0] and not S.table(eight + eight[:1])[0])
''' + s[b:].replace("TEST_ZERO_PC", "TEST_ZERO_R2_PC")
Path("test_zero_r2_pc.py").write_bytes(s.encode("utf-8"))
