"""CL1017-10 section 2: root-partition space gate on 133 before a new seed-07 noise segment.

Usage: runtime/bin/python -I -B tools/space_gate_133.py RUNTIME NOISE_ROOT LO HI
need = 29,016,860,839 B (DenseTNT 07 ledger directory, the DenseTNT 08 start check)
     + B reserve (integer in NOISE_ROOT/B_RESERVE_BYTES, set by the executor: the bytes the 08 certificate B part may
       still write on this partition)
     + expected bytes of segment [LO, HI) = its actions x bytes per action.
Bytes per action: the largest measured over this run's verified segments (bytes on disk / actions), or, before any
segment is verified, 47,415 B (the 12-09 measured N1 + N1b + N2 bytes per row; N1 and N1b rows <= actions).
Nothing is deleted, so every local copy is already outside the free bytes.
Prints SPACE_GATE {json}; exit 0 when free >= need, 3 when not or when the reserve file is missing or malformed.
"""
import json
import os
import shutil
import sys
from pathlib import Path

DENSETNT_07_LEDGER_BYTES = 29016860839
PRIOR_BYTES_PER_ACTION = 15683 + 15920 + 15812


def tree_bytes(p):
    return sum(f.stat().st_size for f in Path(p).rglob("*") if f.is_file())


def main():
    runtime, root, lo, hi = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    if not root.is_absolute():
        root = runtime / root
    acts = [w["n_actions"] for w in json.loads((runtime / "full_inputs" / "SELECTION.json").read_text())["windows"]]
    if not 0 <= lo < hi <= len(acts):
        print("SPACE_GATE_REFUSED range outside the manifest", flush=True)
        return 3
    try:
        reserve = int((root / "B_RESERVE_BYTES").read_text().strip())
        assert reserve >= 0
    except Exception as exc:
        print("SPACE_GATE_REFUSED B reserve file missing or malformed: %r" % (exc,), flush=True)
        return 3
    measured = []
    for seg in sorted(root.glob("seg_*")):
        v = seg / "SEG_VERIFIED.json"
        if v.is_file():
            r = json.loads(v.read_text())["range"]
            a = sum(acts[r[0]:r[1]])
            measured.append({"segment": seg.name, "bytes": tree_bytes(seg), "actions": a})
    bpa = max((m["bytes"] / m["actions"] for m in measured), default=float(PRIOR_BYTES_PER_ACTION))
    seg_actions = sum(acts[lo:hi])
    seg_bytes = int(seg_actions * bpa + 0.999999)
    need = DENSETNT_07_LEDGER_BYTES + reserve + seg_bytes
    free = shutil.disk_usage(str(runtime)).free
    out = {"range": [lo, hi], "free": free, "need": need, "densetnt_07_ledger": DENSETNT_07_LEDGER_BYTES,
           "b_reserve": reserve, "segment_actions": seg_actions, "bytes_per_action": bpa,
           "bytes_per_action_source": "measured" if measured else "prior_12_09", "segment_expected_bytes": seg_bytes,
           "measured_segments": measured, "pass": free >= need}
    print("SPACE_GATE", json.dumps(out, sort_keys=True), flush=True)
    return 0 if free >= need else 3


if __name__ == "__main__":
    sys.exit(main())
