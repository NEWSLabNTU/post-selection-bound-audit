from pathlib import Path
p = Path("../cl1123_zero/pc_world_r2.py"); s = p.read_text(encoding="utf-8")
s = s.replace('HERE / "pc_world.py"', 'HERE / "pc_world_r2.py"').replace('tools/pc_world.py', 'tools/pc_world_r2.py'); p.write_bytes(s.encode())
p = Path("v3/test_resume_pc_r3.py"); s = p.read_text(encoding="utf-8")
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
# the programs installed since 13:25 (v2) stand at first; the fault is the one of 13:55
r('shutil.copyfile(RT / "formal/LEDGER.jsonl", home / "formal_LEDGER_s06.jsonl")\n', 'for n in ("zero_share.py", "verify_zero_seg.py"):\n    put(HERE.parent / "v2" / n, n)\nshutil.copyfile(RT / "formal/LEDGER.jsonl", home / "formal_LEDGER_s06.jsonl")\n')
r('(RT / "FAULT").write_text("two_mm\\n")', '(RT / "FAULT").write_text("top1\\n")')
r("installed programs: stop at the first window of check R", "programs of 13:25: stop at the first window whose Top-1 differs in the last batch")
r('v["start_receipts_without_host"] == 1', 'v["start_receipts_without_host"] == 0 and v["R"]["windows_top1_differs_in_last_batch"] == 14')
r("one START receipt without a host name", "Top-1 counted in each")
p.write_bytes(s.encode())
