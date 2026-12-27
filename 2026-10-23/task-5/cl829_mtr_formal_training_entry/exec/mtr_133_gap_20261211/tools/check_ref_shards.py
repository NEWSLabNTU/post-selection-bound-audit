"""CL1017-07: compare the sha256sum lines printed on 133 for the relayed reference shards with the picked ledger rows.

Usage: python -B check_ref_shards.py PICKS_JSON RELAY_STDOUT
Prints REF_SHARDS_MATCH n or REF_SHARDS_DIFFER with the differing files; exit 0 / 3.
"""
import json
import re
import sys
from pathlib import Path


def main():
    picks = json.loads(Path(sys.argv[1]).read_text())["windows"]
    seen = {}
    for line in Path(sys.argv[2]).read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  (w/[0-9a-f]+\.npz)", line)
        if m:
            seen[m.group(2)] = m.group(1)
    want = {p["file"]: p["sha256"] for p in picks}
    bad = sorted(f for f in set(want) | set(seen) if want.get(f) != seen.get(f))
    if bad:
        print("REF_SHARDS_DIFFER", len(bad), bad[:5])
        raise SystemExit(3)
    print("REF_SHARDS_MATCH", len(want))


if __name__ == "__main__":
    main()
