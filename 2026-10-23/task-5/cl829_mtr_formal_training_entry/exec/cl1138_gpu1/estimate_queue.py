"""CL1132 (time before computing) and CL1138 (queue table): forward passes, speeds and expected times of the remaining rows.
usage: python -I -B estimate_queue.py QUEUE_TABLE_OUT.tsv      reads its speeds from stored records (named below); prints what the delivery cites."""
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

E = Path(__file__).resolve().parent.parent
G = E / "mtr_133_gap_20261211"
F = "%m-%d %H:%M"


def line(p, pattern):
    for n, x in enumerate((E / p).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        m = re.search(pattern, x)
        if m:
            print("SOURCE %s:%d %s" % (p, n, m.group(0)[:160]))
            return m
    raise SystemExit("not found: %s in %s" % (pattern, p))


cert139 = float(line("mtr_133_gap_20261211/records/SPLIT_ESTIMATE_01.txt", r"actions_per_s ([0-9.]+)").group(1))
shared139 = float(line("cl1118_inputs/records/M0_NUMBERS_01.txt", r"CERT rate since 19:42 ([0-9.]+) actions/s").group(1))
n1_s, n2_s = map(float, line("cl1118_inputs/records/M0_NUMBERS_01.txt", r"SPEED 133 .*reg_0p1m ([0-9.]+) rows/s, reg_n2_0p01m ([0-9.]+) rows/s").groups())
t80 = [datetime.strptime("2026-" + x, "2026-%m-%d %H:%M") for x in line("cl1118_inputs/records/M0_NUMBERS_01.txt", r"SEED 08 every planned noise item ends (12-14 \d\d:\d\d) to (12-14 \d\d:\d\d)").groups()]
n = int(line("cl1123_zero/records/ssh133_01_precheck.txt", r"ORDER_ROWS 06 windows 5858 rows (\d+)").group(1))
check = int(line("cl1123_zero/records/ssh133_01_precheck.txt", r'ZERO 06 .*"actions": (\d+)').group(1))
part = {}
for f in ("ssh133_69_cert.txt", "ssh133_71_now.txt", "SHARE_STATE_133_01.txt"):
    for x in (G / "records" / f).read_text(encoding="utf-8", errors="replace").splitlines():
        for q in re.findall(r'\{[^{}]*"cum_actions"[^{}]*\}', x):
            r = json.loads(q)
            if "t_end" in r:
                part.setdefault(r["cum_actions"], (r["t_end"], f))
a, b = min(part), max(part)
assert len(part) >= 2
cert133 = (b - a) / (part[b][0] - part[a][0])
print("SOURCE 133 certificate part B: cum_actions %d (%s) to %d (%s), %.0f s" % (a, part[a][1], b, part[b][1], part[b][0] - part[a][0]))
hours = lambda k, v: k / v / 3600
print("SINGLE_ACTION_SPEED 133 %.1f actions/s (08 certificate part B); 139 %.2f (07 certificate), %.2f with other users' processes on the card" % (cert133, cert139, shared139))
print("FORWARDS twin per seed %d (one action per call), three seeds %d; check before each twin %d" % (n, 3 * n, check))
print("TWIN_HOURS per seed %.2f at %.1f/s, %.2f at %.2f/s, %.2f at %.2f/s" % (hours(n, cert133), cert133, hours(n, cert139), cert139, hours(n, shared139), shared139))
print("CHECK_MINUTES before each twin %.1f to %.1f" % (60 * hours(check, cert133), 60 * hours(check, shared139)))
order = (5858 / cert133 / 3600, 5858 * 128 / n2_s / 3600)   # one call per window: between a single-action call and a full batch of 128
zero = (3150786 / n2_s + 2996460 / n1_s) / 3600   # V runs the N2 packing, R the N1 packing
print("ORDER_LEDGER_MINUTES per seed %.0f to %.0f (5858 calls; not measured yet)" % (60 * order[0], 60 * order[1]))
print("V_AND_R_HOURS per seed on one card %.2f (V 3150786 rows at %.1f/s, R 2996460 rows at %.1f/s)" % (zero, n2_s, n1_s))
slow = cert139 / shared139
low = order[0] + 2 * hours(check, cert133) + hours(n, cert133)
high = order[1] + 2 * hours(check, shared139) + hours(n, shared139)
chain = datetime(2026, 12, 14, 6, 44)
rows = []


def put(seed, what, host, card, t0, t1, note):
    span = lambda x: x[0].strftime(F) + " - " + x[1].strftime(F) if x else "not estimated"
    rows.append("\t".join([seed, what, host, card, span(t0), span(t1), note]))


H = lambda t, x: t + timedelta(hours=x)
g = "GPU1 GPU-3eb3c46a"
p1 = (H(chain, order[0] + hours(check, cert133)), H(chain, order[1] + hours(check, shared139)))
p2, p3 = (H(chain, low), H(chain, high)), (H(chain, low + zero), H(chain, high + zero * slow))
put("06", "order: formal ledger with its check", "241", g, (chain, chain), p1, "start = end of the Wayformer 07 chain, if approved by then")
put("06", "order: certificate twin with its check", "241", g, p1, p2, "after the formal ledger was read back")
put("06", "zero arms V and R, 8 segments", "241", g, p2, p3, "upper end: card shared with another program")
q = [(H(t80[0], low), H(t80[1], high)), None]
q[1] = (H(q[0][0], zero), H(q[0][1], zero * slow))
for s in ("07", "08"):
    put(s, "order: formal ledger and twin with their checks", "139 or 133", "GPU-e60def5c or GPU-d009f623", t80, q[0], "each host takes one seed; start = end of the 80 shared noise rows")
    put(s, "zero arms V and R, 8 segments", "139 and 133", "GPU-e60def5c and GPU-d009f623", q[0], q[1], "16 segments of both seeds, each taken by one host")
for s in ("06", "07", "08"):
    put(s, "K, keys to tags", "139", "no card (CPU)", None, None, "CPU at nice 19, any time after the install; duration not measured yet")
Path(sys.argv[1]).write_bytes(("seed\tledger\thost\tcard\tstart\tend\tnote\n" + "\n".join(rows) + "\n").encode())
print("\n".join("QUEUE " + r.replace("\t", " ; ") for r in rows))
