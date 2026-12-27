"""CL1123 section A: makes zero_share.py from noise_share.py (a6ec922a...), the program that computes the positive arms on 133, by exact
replacements, so that model build, inputs, batches, shard and ledger writing stay its own lines. Run in this folder; also writes
DIFF_noise_share__zero_share.txt. Refuses when the source digest or the count of a replaced text is not as expected."""
import difflib
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "mtr_133_gap_20261211/share_s34/noise_share.py"
SRC_SHA = "a6ec922a1995c5ce64318f355ceb9906b76c2dfda31c7809f3716384f09d6e5b"
OUT, DIFF = HERE / "zero_share.py", HERE / "DIFF_noise_share__zero_share.txt"

DOC_OLD_START, DOC_OLD_END = '"""CL1020-34 section B:', '(resumable).\n"""\n'
DOC_NEW = '''"""CL1123 section A: the zero-amplitude ledgers of one segment, N2 (check V) and N1 (check R), one seed. Made from noise_share.py
(a6ec922a), the program of the positive arms, by build_zero_share_r1.py: same inputs, model build, production functions
noise_n2_window and noise_try_window, batches, shard bytes, ledger lines, writer. Only differences: both amplitude tables hold 0 while
those functions run, and each window is checked as soon as it is forwarded:
  inputs  the N2 arrays of the window and the first N1 batch equal the stored input bit for bit
  V       the complete output of the N2 ledger call, written with the formal writer's own lines, has the SHA-256 that the formal
          LEDGER.jsonl of the seed records for the window, so every stored field of every action is bitwise equal
  R       every N1 row against the window's S0 (action 0 of that N2 ledger): x and y of the 30 stored steps, for the six modes the S0
          forward returned and for all 64 queries; full-64 Top-1; mode probabilities
A window that fails V, or R (Top-1 differs or a difference above 1e-3 m), is written and then the program ends with exit 4.
Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them; ZERO_FORMAL_LEDGER = the seed's formal LEDGER.jsonl):
  runtime/bin/python -Bu zero_share.py RUNTIME SEG_DIR SEED zero 0 LO HI STOP_FILE LEDGER_DIR [synthetic]
CHECK.jsonl in LEDGER_DIR (copied to SEG_DIR when complete) has one line per window. No labels, no scoring. Exit 0 done or stopped at a
boundary, 3 refused, 4 a check failed, 5 a file could not be written or read (resumable).
"""
'''
NEW_FUNCTIONS = '''FORMAL_LEDGER_SHA = {"06": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87",
                     "07": "3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4",
                     "08": "0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55"}
LIMIT_M, CAUSE_M = 1e-3, 1e-4
FULL = {}   # complete output of the last ledger_window call
_ledger_window = b.ledger_window


def keep_full(*args):
    out, side = _ledger_window(*args)
    FULL.update(out=out, side=side)
    return out, side


b.ledger_window = keep_full


def zero_window(adapter, kind, meta, arrays, idx, budget, rec):
    """The production function of this kind with both amplitude tables at 0, after comparing its input with the stored input."""
    keep = b.N1_AMPLITUDES, b.N2_EPSILONS
    b.N1_AMPLITUDES, b.N2_EPSILONS = (0.0,) * len(keep[0]), (0.0,) * len(keep[1])
    try:
        if kind == "n2":
            moved, _ = b.n2_perturb(meta, arrays, idx, 0.0)
            same = set(moved) == set(arrays) and all(b.bitwise_equal(moved[k], arrays[k]) for k in arrays)
        else:
            table = b.noise_tries(kind, meta, idx)
            n = min(128, len(table["try_index"]))
            x, _, _ = b.build_noise_batch(kind, {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}, table, 0, n, 0.0)
            same = all(b.bitwise_equal(x[f], np.repeat(arrays["s0_" + f][None], n, axis=0)) for f in b.AGENT_FIELDS)
        if not same:
            raise b.Refused("%s input of window %s at amplitude 0 is not the stored input" % (kind, meta["window_id"]))
        fn = b.noise_n2_window if kind == "n2" else lambda *a: b.noise_try_window(a[0], kind, *a[1:])
        return fn(adapter, meta, arrays, idx, budget, rec)
    finally:
        b.N1_AMPLITUDES, b.N2_EPSILONS = keep


def formal_sha(out, side, digest):
    """SHA-256 of the shard the formal writer makes of this output (womd_production_s06.py, same lines for 07 and 08)."""
    side = dict(side, input_sha256=digest, seed=b.SEED, packing="formal", checkpoint_sha256=z.CKPT_SHA)
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(b.canonical_json(side).encode(), dtype=np.uint8), **out)
    return b.sha_bytes(buf.getvalue())


def against_s0(out, s0):
    """Every N1 row against the window's S0."""
    six = [int(v) for v in s0["kept_ids"]]
    res = {"rows": len(out["top1"]), "max_six_m": 0.0, "max_64_m": 0.0, "max_prob": 0.0, "rows_six_above_1e-4": 0, "rows_64_above_1e-4": 0,
           "top1_differs": int((out["top1"] != s0["top1"]).sum()), "kept_ids_or_order_differ": int((out["kept_ids"] != s0["kept_ids"]).any(axis=1).sum())}
    for lo in range(0, res["rows"], 512):
        d = np.abs(out["traj"][lo:lo + 512].astype(np.float64) - s0["traj"]).reshape(-1, 64, s0["traj"][0].size).max(axis=2)
        res["max_64_m"], res["max_six_m"] = max(res["max_64_m"], float(d.max())), max(res["max_six_m"], float(d[:, six].max()))
        res["rows_six_above_1e-4"] += int((d[:, six].max(axis=1) > CAUSE_M).sum())
        res["rows_64_above_1e-4"] += int((d.max(axis=1) > CAUSE_M).sum())
        res["max_prob"] = max(res["max_prob"], float(np.abs(out["probs"][lo:lo + 512].astype(np.float64) - s0["probs"]).max()))
    res["pass"] = res["top1_differs"] == 0 and res["max_six_m"] <= LIMIT_M and res["max_64_m"] <= LIMIT_M
    return res


def load_formal(seed, mode):
    path = os.environ["ZERO_FORMAL_LEDGER"]
    if mode == "real" and b.sha256_file(path) != FORMAL_LEDGER_SHA[seed]:
        raise b.Refused("formal ledger index of seed %s has another digest" % seed)
    return {x["window_id"]: x for x in map(json.loads, Path(path).read_text().splitlines())}


'''
EDITS = [
    ('    if name != "n2_0p01m":\n', '    if name == "zero":\n        r.check_set("0p1m", "0.1")   # the entry still holds the registered amplitudes, seed word and experiment numbers\n'
     '        if text != "0":\n            raise b.Refused("amplitude %r is not 0" % text)\n        return (("n2", 0), ("n1", 0)), {"set": name}\n    if name != "n2_0p01m":\n'),
    ('def plan_of(name, text):\n', NEW_FUNCTIONS + 'def plan_of(name, text):\n'),
    ('    done = load_done(seg, ledgers, kinds)\n', '    formal = load_formal(seed, mode)\n    done = load_done(seg, ledgers, kinds)\n'),
    ('        job = []\n        for kind, idx in plan:\n', '        job, s0, check = [], None, {"ordinal": k, "window_id": meta["window_id"]}\n'
     '        if "n2" in done.get(meta["window_id"], set()):   # a run that ended between the two ledger lines of a window\n'
     '            with np.load(seg / "n2" / ("w/" + b.shard_key(meta["window_id"]) + ".npz"), allow_pickle=False) as x:\n'
     '                s0 = {f: x[f][0] for f in ("traj", "probs", "kept_ids", "top1")}\n        for kind, idx in plan:\n'),
    ('            c.FED.update(meta=meta, arrays=arrays, amp_idx=idx, n2=kind == "n2")\n            if kind == "n2":\n'
     '                out, side = b.noise_n2_window(adapter, meta, arrays, idx, budget, rec)\n            else:\n'
     '                out, side = b.noise_try_window(adapter, kind, meta, arrays, idx, budget, rec)\n            c.FED.clear()\n',
     '            out, side = zero_window(adapter, kind, meta, arrays, idx, budget, rec)\n            if kind == "n2":\n'
     '                s0, row = {f: out[f][0] for f in ("traj", "probs", "kept_ids", "top1")}, formal[meta["window_id"]]\n'
     '                got = formal_sha(FULL["out"], FULL["side"], digest)\n'
     '                check["V"] = {"actions": int(side["n_rows"]), "formal_sha256": row["sha256"], "rebuilt_sha256": got,\n'
     '                              "pass": got == row["sha256"] and row["n_actions"] == side["n_rows"]}\n            else:\n'
     '                check["R"] = against_s0(out, s0)\n'),
    ('        if job:\n            writer.put(seg, job)\n', '        if job:\n            writer.put(seg, job)\n            with open(ledgers / "CHECK.jsonl", "a", encoding="utf-8") as f:\n'
     '                f.write(b.canonical_json(check) + "\\n")\n            failed = [q for q in "VR" if not check.get(q, {"pass": True})["pass"]]\n'),
    ('        stats["windows"] += 1\n        if stats["windows"] == 1', '        stats["windows"] += 1\n        if failed and mode == "real":\n'
     '            reason = "check failed: " + " ".join(failed)\n            print("ZERO_CHECK_FAILED", json.dumps(check, sort_keys=True), flush=True)\n            break\n'
     '        if stats["windows"] == 1'),
    ('            b.atomic_write_bytes(str(seg / kind / "LEDGER.jsonl"), text)\n', '            b.atomic_write_bytes(str(seg / kind / "LEDGER.jsonl"), text)\n'
     '        b.atomic_write_bytes(str(seg / "CHECK.jsonl"), (ledgers / "CHECK.jsonl").read_bytes())\n'),
    ('    print("NOISE_END", json.dumps(summary, sort_keys=True), flush=True)\n', '    print("NOISE_END", json.dumps(summary, sort_keys=True), flush=True)\n    return 4 if reason.startswith("check failed") else 0\n'),
    ('    try:\n        main()\n    except b.Refused as exc:\n', '    try:\n        sys.exit(main())\n    except b.Refused as exc:\n'),
]


def main():
    raw = SRC.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SRC_SHA:
        raise SystemExit("BUILD_REFUSED source digest")
    old = raw.decode("utf-8")
    a, e = old.index(DOC_OLD_START), old.index(DOC_OLD_END) + len(DOC_OLD_END)
    new = old[:a] + DOC_NEW + old[e:]
    for k, (x, y) in enumerate(EDITS):
        if new.count(x) != 1:
            raise SystemExit("BUILD_REFUSED edit %d occurs %d times" % (k, new.count(x)))
        new = new.replace(x, y)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    with open(DIFF, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), "noise_share.py", "zero_share.py"))
    compile(new, str(OUT), "exec")
    print("BUILD_OK edits %d lines %d -> %d" % (len(EDITS), old.count("\n"), new.count("\n")))


if __name__ == "__main__":
    sys.exit(main())
