from pathlib import Path
def sub(src, dst, pairs):
    s = Path(src).read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, a; s = s.replace(a, b)
    Path(dst).write_bytes(s.encode())
sub("../cl1123_zero/pc_world.py", "../cl1123_zero/pc_world_r2.py", [('        if self.fault == "top1" and same:', '        full = n == 128 and (agents["obj_trajs_pos"] == agents["obj_trajs_pos"][:1]).all()\n        if (self.fault == "top1" and same) or (self.fault == "top1_full" and full):')])
sub("v2/test_zero_r2_pc.py", "v3/test_zero_r3_pc.py", [("import pc_world as W", "import pc_world_r2 as W"),
 ('''case("Top-1 differs in the last batches: the run stops at that window with exit 4", rc == 4 and "ZERO_CHECK_FAILED" in text and '"stop_reason": "check failed: R Top-1"' in text and '"windows_this_process": 1,' in text, text)
''', '''ok2, out2 = check(s2)
nw = out["totals"]["R_windows"]
case("Top-1 differs in the last batches: the run goes on to the end, every window is counted and not passed, the segment is verified as NOT_PASSED", rc == 0 and "ZERO_CHECK_FAILED" not in text and '"range_complete": true' in text and ok2
     and out2["R"]["windows_top1_differs_in_last_batch"] == nw == out2["R"]["windows_not_passed"] and out2["R_registered"] == "NOT_PASSED", out2["R"] if ok2 else out2)
tl = [json.loads(x) for x in (s2 / "R_WINDOWS.jsonl").read_text().splitlines()] if ok2 else []
case("its window lines: the rows of the last batch, none of the full batches, the gap of the two largest probabilities", tl and all(x["last_batch_top1_differs"] == x["last_batch_rows"] and x["full_batches_top1_differs"] == 0 and 0 <= x["s0_gap_first_second"] < 1 for x in tl), tl[:1])
s2, rc, text = zero("run_top1_full", fault="top1_full")
case("Top-1 differs in a full batch: the run stops at that window with exit 4", rc == 4 and "ZERO_CHECK_FAILED" in text and '"stop_reason": "check failed: R Top-1"' in text and '"windows_this_process": 1,' in text, text)
'''),
 ('case("stored Top-1 of one row changed, trajectories within tolerance: the segment check fails", not ok2 and str(why).startswith("R: Top-1"), why)\n',
  '''case("stored Top-1 of one row of a full batch changed, trajectories within tolerance: the segment check fails", not ok2 and str(why).startswith("R: Top-1"), why)


def top1_last(a, s):
    a["top1"][-1] = (int(a["top1"][-1]) + 1) % 64


s2 = copy(seg, "top1_last")
rewrite(s2, "n1", 4, top1_last)
ok2, out2 = check(s2)
case("stored Top-1 of the last row changed: verified, counted in one window, R NOT_PASSED", ok2 and out2["R"]["windows_top1_differs_in_last_batch"] == 1 == out2["R"]["windows_not_passed"] and out2["R_registered"] == "NOT_PASSED", out2 if not ok2 else out2["R"])
''')])
s = Path("v2/test_resume_pc_r2.py").read_text(encoding="utf-8")
sub("v2/test_resume_pc_r2.py", "v3/test_resume_pc_r3.py", [("(RT / \"FAULT\").write_text(\"top1\\n\")", "(RT / \"FAULT\").write_text(\"top1_full\\n\")"), ("another Top-1 in the last batches", "another Top-1 in a full batch")] + ([("pc_world as W", "pc_world_r2 as W")] if "pc_world as W" in s else []) + ([("from pc_world import", "from pc_world_r2 import")] if "from pc_world import" in s else []))
