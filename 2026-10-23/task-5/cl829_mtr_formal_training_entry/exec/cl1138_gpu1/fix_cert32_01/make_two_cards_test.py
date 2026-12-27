"""test_two_cards_pc.py from test_real_argv_pc.py: after the stop, the queue of GPU1 goes on and a second instance of the same program, named 241g0, with its own work folder takes rows from the
same table at the same time (GPU0, CL1166 section 2 item 3). usage: python -I -B make_two_cards_test.py"""
from pathlib import Path
s = Path("test_real_argv_pc.py").read_bytes().decode("utf-8")
a = s.index("q = Host(C)\nrc = q.main()\n"); b = s.index("# a real difference must still stop")
new = '''import threading
g0 = ROOT / "run_s06_gpu0"
g0.mkdir()
c0 = dict(C, work=str(g0), dense_pattern=None)
q, p0, rcs = Host(C), Host(c0), {}
p0.host = "241g0"
t = [threading.Thread(target=lambda n=n, x=x: rcs.__setitem__(n, x.main())) for n, x in (("g1", q), ("g0", p0))]
[x.start() for x in t]
[x.join() for x in t]
owners = {p.name: p.read_text().split(" ")[0] for p in (work / "claims").iterdir()}
case("both instances end with 0; four rows, each with one owner; both took rows", rcs == {"g1": 0, "g0": 0} and len(owners) == 4 and {x.split("-")[0] for x in owners.values()} == {"241", "241g0"}, owners)
case("the order row went on under its first token", owners["order__06"] == "241-1")
case("the formal order ledger was neither computed again nor changed", keep == {p.relative_to(formal).as_posix(): sha(p) for p in formal.rglob("*") if p.is_file()})
case("GPU0 made its own 32-window check before its first segment", (out / "s06_order/HOST_CHECK_formal_241g0.json").is_file() and [x for x in p0.lines if "ZQ_STEP " in x][0].split(" ")[2] == "06_zero32", [x for x in p0.lines if "ZQ_STEP " in x][0])
case("certificate twin verified while the other instance computed segments", (out / "s06_ordercert/ledger/ORDERCERT_VERIFIED.json").is_file())
segs = sorted(p.name for p in (out / "s06_zero/zero").glob("seg_*"))
case("three zero segments verified and placed, nothing left in the writing folders", segs == ["seg_0000_0014", "seg_0014_0028", "seg_0028_0040"] and not [x for d in (out / "s06_zero/zero").glob("writing_*") for x in d.iterdir()], segs)
print("TEST_TWO_CARDS_PC", sum(RES), "of", len(RES), "ALL_PASS" if all(RES) else "FAIL")
sys.exit(0 if all(RES) else 1)
'''
Path("test_two_cards_pc.py").write_bytes((s[:a] + new).encode("utf-8")); print("written")
