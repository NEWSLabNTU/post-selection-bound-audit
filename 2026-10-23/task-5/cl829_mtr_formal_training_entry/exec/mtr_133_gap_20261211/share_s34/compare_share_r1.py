"""Rehearsal only: two segment folders hold the same shards bit for bit and the same ledger lines in the same order.
usage: python -I -B compare_share_r1.py SEG_A SEG_B KIND..."""
import sys
from pathlib import Path
a, b, n = Path(sys.argv[1]), Path(sys.argv[2]), 0
for k in sys.argv[3:]:
    fa, fb = (sorted(p.name for p in (x / k / "w").iterdir()) for x in (a, b))
    assert fa == fb and fa, (k, len(fa), len(fb))
    for f in fa:
        assert (a / k / "w" / f).read_bytes() == (b / k / "w" / f).read_bytes(), (k, f)
        n += 1
    assert (a / k / "LEDGER.jsonl").read_bytes() == (b / k / "LEDGER.jsonl").read_bytes(), k
print("SHARE_SAME shards", n, "kinds", len(sys.argv) - 3)
