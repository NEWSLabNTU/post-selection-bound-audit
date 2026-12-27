"""CL1023 (coordinator's own estimate, not a measurement): when 133 and 139 finish the MTR WOMD noise and curve
queue if the DenseTNT seed-08 main ledger runs on 133 first.

Usage: python est_133_with_dense08.py S34_PROJECTION_01.txt OUT.txt
Reads the executor's projection (two blocks: start 07:00 and start 07:50). Per block it takes
  own133_h   = hours of the five OWN 133 rows (first start to last end)
  shared0    = start of the first SHARED row
  end_both   = "END both" time, end_139_alone = "(139 alone it would be ...)" time
The speed of 133 relative to 139 on shared rows follows from the two ends:
  ratio = (end_139_alone - shared0) / (end_both - shared0) - 1
Assumptions written into the output: the DenseTNT ledger starts on 133 at DENSE_START and takes DENSE_H hours; while it
runs the queue of 133 starts nothing (share_queue_r1.sh line 53); afterwards 133 computes its own rows, then claims
shared rows; 139 is not slowed. Nothing here accounts for the certificate part ending later than projected.
"""
import re
import sys
from datetime import datetime, timedelta

DENSE_START = datetime(2026, 12, 13, 3, 15)  # ledger snapshot line 210: estimate, not a measurement
DENSE_H = (20.4, 28.4)  # cl993 SERVER_WORK_TO_1229_20261211.md row S5: estimate from seeds 06 and 07


def t(text):
    return datetime.strptime("2026-" + text, "%Y-%m-%d %H:%M")


def blocks(lines):
    cur = None
    for line in lines:
        if line.startswith("START "):
            cur = {"own133": [], "shared": []}
            yield cur
        m = re.match(r"OWN 133 .*: (\d\d-\d\d \d\d:\d\d) to (\d\d-\d\d \d\d:\d\d)$", line)
        if m:
            cur["own133"].append((t(m.group(1)), t(m.group(2))))
        m = re.match(r"SHARED .*: (\d\d-\d\d \d\d:\d\d) to (\d\d-\d\d \d\d:\d\d)$", line)
        if m:
            cur["shared"].append((t(m.group(1)), t(m.group(2))))
        m = re.match(r"END both (\d\d-\d\d \d\d:\d\d) \(139 alone it would be (\d\d-\d\d \d\d:\d\d)\)", line)
        if m:
            cur["end_both"], cur["end_alone"] = t(m.group(1)), t(m.group(2))


def main():
    lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
    out = []
    ends = []
    for k, blk in enumerate(list(blocks(lines)), start=1):
        if len(blk["own133"]) != 5 or len(blk["shared"]) != 10 or "end_both" not in blk:
            raise SystemExit("block %d: unexpected projection layout" % k)
        own_h = (blk["own133"][-1][1] - blk["own133"][0][0]).total_seconds() / 3600
        shared0 = blk["shared"][0][0]
        ratio = (blk["end_alone"] - shared0) / (blk["end_both"] - shared0) - 1
        out.append("BLOCK %d own133_h %.2f shared_start %s end_both %s end_139_alone %s ratio_133_to_139 %.3f"
                   % (k, own_h, shared0.strftime("%m-%d %H:%M"), blk["end_both"].strftime("%m-%d %H:%M"),
                      blk["end_alone"].strftime("%m-%d %H:%M"), ratio))
        for d in DENSE_H:
            dense_end = DENSE_START + timedelta(hours=d)
            join = dense_end + timedelta(hours=own_h)
            if join >= blk["end_alone"]:
                end = join
                note = "139 has finished the shared rows before 133 joins"
            else:
                left = (blk["end_alone"] - join).total_seconds() / 3600
                end = join + timedelta(hours=left / (1 + ratio))
                note = "shared rows left for both at the join: %.2f h of 139 alone" % left
            ends.append(end)
            out.append("CASE block %d dense_h %.1f: dense ends %s, 133 joins the shared rows %s, both end %s (%s)"
                       % (k, d, dense_end.strftime("%m-%d %H:%M"), join.strftime("%m-%d %H:%M"),
                          end.strftime("%m-%d %H:%M"), note))
    out.append("RANGE both hosts end between %s and %s" % (min(ends).strftime("%m-%d %H:%M"), max(ends).strftime("%m-%d %H:%M")))
    out.append("ASSUMED dense start %s, dense hours %.1f to %.1f, 139 not slowed, certificate part ends as projected"
               % (DENSE_START.strftime("%m-%d %H:%M"), DENSE_H[0], DENSE_H[1]))
    open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
