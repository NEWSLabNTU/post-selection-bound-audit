"""CL1017-13 planning aid (no server access): seed-07 certificate speed on 139 and the A/B window split it implies.

Usage: python -B split_estimate_ab.py LEDGER_JSONL CERT_START CERT_READ WINDOWS_DONE DELTA_H R133 [R133 ...]
  LEDGER_JSONL   the seed-07 formal LEDGER.jsonl copied from 139 (manifest order; n_actions per window)
  CERT_START     139-clock start of the seed-07 certificate stage, e.g. 2026-12-10T18:03:41
  CERT_READ      139-clock time of a progress reading, e.g. 2026-12-11T23:02:46
  WINDOWS_DONE   windows done at that reading (the certificate runs in manifest order)
  DELTA_H        hours by which certificate A on 139 starts after certificate B on 133 (the 08 formal ledger first)
  R133           candidate certificate speeds on 133, actions per second
For each R133: B = (T / r139 + delta) / (1 / r133 + 1 / r139) actions, cut at a window boundary so that
A = windows [0, k) and B = windows [k, 5858); both finish times are printed. Assumes the 08 certificate has the same
windows and actions as 07 (same inputs) and constant speeds; an estimate only.
"""
import json
import sys
from datetime import datetime


def main():
    rows = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8").read().splitlines()]
    acts = [int(r["n_actions"]) for r in rows]
    t0, t1 = datetime.fromisoformat(sys.argv[2]), datetime.fromisoformat(sys.argv[3])
    done, delta_h = int(sys.argv[4]), float(sys.argv[5])
    total = sum(acts)
    secs = (t1 - t0).total_seconds()
    r139 = sum(acts[:done]) / secs
    print("TOTAL windows %d actions %d" % (len(acts), total))
    print("R139 windows_done %d actions_done %d seconds %.0f actions_per_s %.2f" % (done, sum(acts[:done]), secs, r139))
    cum = [0]
    for a in acts:
        cum.append(cum[-1] + a)
    for r133 in map(float, sys.argv[6:]):
        b_target = (total / r139 + delta_h * 3600) / (1 / r133 + 1 / r139)
        k = min(range(len(acts) + 1), key=lambda i: abs((total - cum[i]) - b_target))
        a_act, b_act = cum[k], total - cum[k]
        print("SPLIT r133 %.1f k %d A_windows %d A_actions %d A_hours_incl_delta %.2f B_windows %d B_actions %d B_hours %.2f"
              % (r133, k, k, a_act, delta_h + a_act / r139 / 3600, len(acts) - k, b_act, b_act / r133 / 3600))


if __name__ == "__main__":
    main()
