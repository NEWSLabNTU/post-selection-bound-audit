from pathlib import Path
def edit(src, dst, pairs):
    s = Path(src).read_text(encoding="utf-8")
    for a, b in pairs:
        assert s.count(a) == 1, (src, s.count(a), a)
        s = s.replace(a, b)
    Path(dst).write_bytes(s.encode("utf-8"))
edit("pos_queue.py", "pos_queue.py", [
 ("check  1 the 32-window zero check against the formal ledger of seed 06 (zero32.py, host_check.py)   2 the first `repro_hi` windows",
  "check  1 the 32-window zero check against the formal ledger of seed 06 (zero32.py, host_check.py)   2 only when CONFIG names a reference (repro; null = off, because\n       CL1172 does not release computing finished positive rows again): the first `hi` windows"),
 ('        seg, lo, hi = folder / "repro" / ("seg_%04d_%04d" % (0, ref["hi"])), 0, ref["hi"]\n',
  '        if ref is None:\n            done.write_text(json.dumps({"host_check": str(receipt), "host_check_sha256": sha(receipt.read_bytes()), "repro": None, "pass": True}, sort_keys=True) + "\\n")\n'
  '            return self.log("PQ_CHECK_PASS", sha(done.read_bytes()), "32 windows, no positive row computed")\n        seg, lo, hi = folder / "repro" / ("seg_%04d_%04d" % (0, ref["hi"])), 0, ref["hi"]\n')])
edit("test_pos_pc_r2.py", "test_pos_pc_r3.py", [
 ('a = Host(conf("a"))\ncase("another digest of the list: refused"',
  'a = Host(conf("e", repro=None))\nrc = a.main(["check"])\nc = json.loads((ROOT / "run_e/CHECK_PASS.json").read_text()) if rc == 0 else {}\ncase("reference off, as on 241: the 32 windows alone, no positive program started", rc == 0 and c["pass"] and c["repro"] is None and not [p for p in (ROOT / "run_e/logs").iterdir() if "repro" in p.name], a.lines[-2])\n'
  'a = Host(conf("a"))\ncase("another digest of the list: refused"'),
 ('for x in ("a",)' if False else 'a = Host(conf("a"))\nrc = a.main(["rows", str(rowsf), sha(rowsf)])\n', 'shutil.move(str(ROOT / "run_a"), str(ROOT / "run_a_with_reference"))\nshutil.copytree(ROOT / "run_e", ROOT / "run_a")   # the rows go on from the check as it is on 241\na = Host(conf("a", repro=None))\nrc = a.main(["rows", str(rowsf), sha(rowsf)])\n'),
 ('    n1 = ROOT / "run_a/ledgers', '    while not (ROOT / "run_a_with_reference").exists():\n        time.sleep(.01)\n    n1 = ROOT / "run_a/ledgers')])
s = Path("superseded/build_send_v1.py").read_text(encoding="utf-8")
a = s.index('     "repro": {'); e = s.index("}}\n", a)
s = s[:a] + '     "repro": None}\n' + s[e + 3:]
s = s.replace('Path("build_01/pos06")', 'Path("build_02/pos06")')
Path("build_send.py").write_bytes(s.encode("utf-8"))
