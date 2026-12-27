"""CL1149 section 4: when do seeds 07 and 08 end with and without zero segments of 08 on 241 GPU1? Times and speeds are those of records/ESTIMATE_01.txt (the delivered queue table).
usage: python -I -B estimate_move.py       Prints the two bounds (first = all cards alone, second = others' processes on every card)."""
import re
from datetime import datetime, timedelta
from pathlib import Path

T = (Path(__file__).resolve().parent / "records/ESTIMATE_01.txt").read_text(encoding="utf-8")
F = "%Y-%m-%d %H:%M"
when = lambda x: datetime.strptime("2026-" + x, F)
end06 = re.search(r"QUEUE 06 ; zero arms.*? ; (12-\d\d \d\d:\d\d) - (12-\d\d \d\d:\d\d) ; upper", T).groups()
row = re.search(r"QUEUE 07 ; order: formal ledger and twin.*?GPU-d009f623 ; (.*?) - (.*?) ; (.*?) - (.*?) ;", T).groups()
zero = re.search(r"QUEUE 07 ; zero arms.*?GPU-d009f623 ; (.*?) - (.*?) ; (.*?) - (.*?) ;", T).groups()
N1, N2 = 2996460, 3150786
ROW_B = 64 * 30 * 2 * 4 + 64 * 4 + 6 * 8 + 2     # traj, probs, kept_ids, top1 of one stored row
print("STORED_ROW_BYTES %d ; V and R of one seed at least %.1f GB" % (ROW_B, ROW_B * (N1 + N2) / 1e9))
print("REFERENCE_32_WINDOWS %.0f MB (55019428180 bytes * 11603 / 3150786 actions)" % (55019428180 * 11603 / N2 / 1e6))


def run(k, reserved):
    """cards 133, 139 free at t80, each first one order row, then zero segments; 241 free at the end of 06 and takes only its reserved segments."""
    t80, order_end = when(row[k]), when(row[2 + k])
    seg = (when(zero[2 + k]) - when(zero[k])) / 8           # 16 segments on two cards: eight each
    here = when(end06[k]) + seg * reserved
    free, left = [order_end, order_end], 16 - reserved
    while left:
        i = free.index(min(free))
        free[i] += seg
        left -= 1
    return here if reserved else None, max(free), seg


for n in (0, 4, 8, 12, 16):
    out = []
    for k in (0, 1):
        here, others, seg = run(k, n)
        out.append("241 %s, 133/139 %s, all %s" % (here.strftime("%m-%d %H:%M") if here else "-", others.strftime("%m-%d %H:%M"), max(x for x in (here, others) if x).strftime("%m-%d %H:%M")))
    print("MOVE %2d segments: %s | %s" % (n, out[0], out[1]))
print("SEGMENT_MINUTES %.0f to %.0f" % tuple(run(k, 0)[2].total_seconds() / 60 for k in (0, 1)))
