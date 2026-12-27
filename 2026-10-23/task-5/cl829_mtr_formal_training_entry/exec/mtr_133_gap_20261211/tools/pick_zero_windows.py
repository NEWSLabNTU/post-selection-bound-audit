"""CL1017-07: pick the seed-07 formal-ledger windows for the zero-amplitude N2 reproduction on 133.

Usage: python -B pick_zero_windows.py LEDGER_JSONL COUNT OUT_JSON
Rule (fixed before any comparison): LEDGER.jsonl is in manifest order; take ordinals k * 5858 // COUNT, k = 0..COUNT-1.
Writes OUT_JSON (must not exist) with ordinal, window_id, file, sha256, n_actions; prints a size summary.
"""
import json
import sys
from pathlib import Path

WINDOWS = 5858


def main():
    ledger, count, out = Path(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
    if out.exists():
        raise SystemExit("output exists")
    rows = [json.loads(line) for line in ledger.read_text().splitlines()]
    if len(rows) != WINDOWS or len({r["window_id"] for r in rows}) != WINDOWS:
        raise SystemExit("ledger is not 5858 distinct windows")
    picks = [dict(rows[k * WINDOWS // count], ordinal=k * WINDOWS // count) for k in range(count)]
    sizes = sorted(p["n_actions"] for p in picks)
    out.write_text(json.dumps({"rule": "ordinal = k * 5858 // %d, k = 0..%d, in LEDGER.jsonl (manifest) order" % (count, count - 1),
                               "count": count, "actions": sum(sizes), "windows": picks}, indent=1))
    print("PICKED", count, "actions", sum(sizes), "min", sizes[0], "median", sizes[len(sizes) // 2], "max", sizes[-1],
          "under_40_actions", sum(s < 40 for s in sizes))


if __name__ == "__main__":
    main()
