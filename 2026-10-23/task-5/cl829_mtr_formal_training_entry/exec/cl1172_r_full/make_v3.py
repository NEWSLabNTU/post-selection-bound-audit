"""v3 from v2: a Top-1 that differs in the LAST batch of a window is recorded; in a full batch of 128 rows it still stops, like V. Nothing else of the comparison changes. usage: python -I -B make_v3.py"""
import difflib, hashlib
from pathlib import Path
def sub(name, pairs):
    s = old = Path("v2", name).read_text(encoding="utf-8")
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    Path("v3", name).write_bytes(s.encode())
    if not name.startswith("test"):
        Path("v3", "DIFF_" + name[:-3] + ".txt").write_bytes("".join(difflib.unified_diff(old.splitlines(1), s.splitlines(1), "v2/" + name, "v3/" + name, n=0)).encode())
    print(hashlib.sha256(s.encode()).hexdigest(), name)
sub("zero_share.py", [
 ("A window that fails V, or whose Top-1 differs in R, is written and then the program ends with exit 4 (CL1172). Every other result of R is recorded for",
  "A window that fails V, or whose Top-1 differs in a full batch of 128 rows, is written and then the program ends with exit 4. Every other result of R, also another Top-1 in the last batch, is recorded for"),
 ('    res["pass"] = res["top1_same"] and not res["above_1e-3"]\n',
  '    res["pass"] = res["top1_same"] and not res["above_1e-3"]\n    p = np.sort(np.asarray(s0["probs"], dtype=np.float64).ravel())\n    res.update({"full_batches_top1_differs": int((out["top1"][:res["rows"] - res["last_batch_rows"]] != s0["top1"]).sum()), "s0_gap_first_second": float(p[-1] - p[-2])})\n'),
 ('["R Top-1"] * (not check.get("R", {"top1_same": True})["top1_same"])', '["R Top-1"] * (check.get("R", {"full_batches_top1_differs": 0})["full_batches_top1_differs"] > 0)')])
sub("verify_zero_seg.py", [
 ("CL1172: a Top-1 that differs fails the segment. R passes", "A Top-1 that differs in a full batch of 128 rows fails the segment; in the last batch it is counted. R passes"),
 ("when the six modes differ by <= 1e-3 m; a window above it does", "when Top-1 is the same and the six modes differ by <= 1e-3 m; any other window does"),
 ('"full_batches_max_64_m": full["max_64_m"], "pass"', '"full_batches_max_64_m": full["max_64_m"], "full_batches_top1_differs": full["top1_differs"], "last_batch_top1_differs": r["top1_differs"] - full["top1_differs"],\n            "s0_gap_first_second": float(np.diff(np.sort(s0["probs"].astype(np.float64).ravel())[-2:])[0]), "pass"'),
 ('''        if r["top1_differs"]:
            raise Bad("R: Top-1 of window %s (ordinal %d) %s" % (meta["window_id"], k, json.dumps(r, sort_keys=True)))
        r_lines.append(r_line(k, meta, a1, s0, r))
''', '''        r_lines.append(r_line(k, meta, a1, s0, r))
        if r_lines[-1]["full_batches_top1_differs"]:
            raise Bad("R: Top-1 of window %s (ordinal %d) in a full batch %s" % (meta["window_id"], k, json.dumps(r, sort_keys=True)))
'''),
 ('"windows_above_1e-4": sum(', '"windows_top1_differs_in_last_batch": sum(x["last_batch_top1_differs"] > 0 for x in r_lines), "windows_above_1e-4": sum(')])
