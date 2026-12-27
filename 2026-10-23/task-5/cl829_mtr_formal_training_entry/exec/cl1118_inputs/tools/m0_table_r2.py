"""CL1118 item M-0: one row per seed and registered noise item, from the two readings records/ssh133_01_m0.txt and records/ssh139_01_m0.txt.
State: rows and windows of the segment receipts (SEG_VERIFIED.json) are summed and compared with the counts of the full input check (T_ROWS).
End times: extrapolation as in share_s34/project_share_r4.py (time = rows / measured rows per second + measured gap), one end per segment; 139 in three
cases because its speed is not measured on these programs yet. Registered arms: 8 + 2 amplitudes plus the two zero-amplitude arms R and V of addendum 01.
r2: see make_m0_table_r2.py.  usage: python -B m0_table_r2.py OUT.tsv OUT.txt        (both must not exist)"""
import datetime, json, re, sys
from pathlib import Path
E = Path(__file__).resolve().parents[2]; G = E / "mtr_133_gap_20261211"; REC = Path(__file__).resolve().parent.parent / "records"
TZ = datetime.timezone(datetime.timedelta(hours=8)); out = []
hm = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M"); ts = lambda s: datetime.datetime.fromisoformat(s).timestamp()
def say(s): out.append(s); print(s)
r133, r139 = [(REC / n).read_text(encoding="utf-8").splitlines() for n in ("ssh133_01_m0.txt", "ssh139_01_m0.txt")]
assert r133[-1] == r139[-1] == "SSH_RC 0"
# expected rows per arm, from the stored result of the full input check
T = {}
for l in (G / "records" / "ssh139_54_tfull.txt").read_text(encoding="utf-8").splitlines():
    m = re.search(r"T_ROWS (n1|n1b|n2) ([0-9.]+) expected (\d+) checked (\d+)", l)
    if m: T[m.group(1), float(m.group(2))] = int(m.group(3)); assert m.group(3) == m.group(4)
assert len(T) == 13, sorted(T)
N1, N2 = T["n1", 0.1], T["n2", 0.1]; assert all(v == (N2 if k[0] == "n2" else N1) for k, v in T.items())
say("ROWS one N1 or N1b arm %d, one N2 arm %d" % (N1, N2))
plan = 8 * N1 + 2 * N2; say("ARMS 8 N1-type + 2 N2 = %d; plus R (one N1-type) and V (one N2) = %d" % (plan, plan + N1 + N2))
doc = (E.parents[1] / "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md").read_text(encoding="utf-8")
signed = int(re.search(r"([0-9,]+) per seed for WOMD", doc).group(1).replace(",", "")); say("SIGNED workload per seed for WOMD %d, equal to 12 arms: %s" % (signed, signed == plan + N1 + N2))
say("MISSING per seed %d, three seeds %d" % (N1 + N2, 3 * (N1 + N2)))
SEG = ["seg_%04d_%04d" % (a, min(a + 750, 5858)) for a in range(0, 5858, 750)]; LOW, HIGH = SEG[:4], SEG[4:]
seg = {} # (seed, set, seg) -> list of (place, receipt)
for l in r133 + r139:
    m = re.match(r"(LOCAL_SEG|NAS_SEG) (\S+)/(s?\S*?)/?(\S+)/(seg_\d{4}_\d{4}) (VERIFIED|NOT_VERIFIED)(.*)", l)
    if not l.startswith(("LOCAL_SEG", "NAS_SEG")): continue
    tag, path, st = l.split(" ")[:3]; a, g = path.split("/")[-2:]; s = re.search(r"(?:womd|/s)(0[678])_", path).group(1)
    assert st == "VERIFIED", l[:200]
    sha = l.split(" ")[4]; j = json.loads(l[l.index("{"):]); assert j["segment"] == g and j["seed"] == 20261000 + int(s)
    seg.setdefault((s, a, g), []).append((("NAS " if tag == "NAS_SEG" else "133 ") + "/".join(path.split("/")[:-1]), sha, j))
for k, v in seg.items(): assert len({x[1] for x in v}) == 1, ("copies differ", k)
say("SEGMENTS verified %d, of these with an equal receipt on the NAS %d" % (len(seg), sum(any(x[0].startswith("NAS") for x in v) for v in seg.values())))
# rows per segment and arm from complete receipts (the same for all seeds)
R = {}
for (s, a, g), v in seg.items():
    for k, x in v[0][2]["kinds"].items(): assert R.setdefault((k, g), x["rows"]) == x["rows"], (k, g)
for l in (G / "records" / "ssh139_21_idle_stdout.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("NOISE_END "):
        j = json.loads(l[10:]); g = "seg_%04d_%04d" % tuple(j["range"])
        for k, n in j["rows"].items(): assert R.setdefault((k, g), n) == n
assert sum(R["n1", g] for g in SEG) == sum(R["n1b", g] for g in SEG) == N1 and sum(R["n2", g] for g in SEG) == N2
KIND = lambda a: ("n1", "n1b", "n2") if a == "reg_0p1m" else ("n2",) if a == "reg_n2_0p01m" else ("n1", "n1b"); rows = lambda a, g: sum(R[k, g] for k in KIND(a))
key = lambda a: "amp" if a.startswith("amp") else a
# speeds of 133 from its queue, the running segment
done, start, gaps, prev, rate = {}, {}, [], None, {}
for l in r133:
    m = re.match(r"Q (\S+) (SQ_\w+) ?(.*)", l)
    if not m: continue
    t, w = ts(m.group(1)), m.group(3).split()
    if m.group(2) == "SQ_SEGMENT_START": start[tuple(w[1:4])] = t
    if m.group(2) == "SQ_COMPUTED":
        d = dict(zip([x.rstrip(":") for x in w[4::2]], map(float, w[5::2]))); done[tuple(w[1:4])] = t; n = rows(w[2], w[3])
        x = rate.setdefault(key(w[2]), [0, 0.0]); x[0] += n; x[1] += d["loop_seconds"]
        if prev: gaps.append(t - prev - d["loop_seconds"])
        prev = t
v133 = {k: a / b for k, (a, b) in rate.items()}; over = sorted(gaps)[len(gaps) // 2]; say("SPEED 133 " + ", ".join("%s %.1f rows/s" % x for x in sorted(v133.items())) + ", gap %.0f s" % over)
run = [k for k in start if k not in done]; assert len(run) == 1; say("RUNNING on 133: %s %s %s since %s" % (*run[0], hm(start[run[0]])))
claimed = {tuple(l.split()[1].split("__")) for l in r139 if l.startswith("CLAIM ")}; TABLE = [tuple(l.split()) for l in (G / "share_s34" / "SHARE_TABLE.txt").read_text(encoding="utf-8").split("\n") if l.strip()]
assert claimed == set(TABLE[:len(claimed)]) and len(TABLE) == 80; say("CLAIMED %d of 80, computed %d" % (len(claimed), sum(k in done for k in claimed)))
# certificate part A on 139
P = lambda n: [json.loads(l) for l in n if l.startswith('{"cum_actions"')]
b = P(r133)[-1]; e = P(r139)[-1]; assert b["ordinal"] == 3645; need = N2 - b["cum_actions"]; left = need - e["cum_actions"]; ce = {}
say("CERT part B windows %d actions %d; part A window %d actions %d of %d; both %.1f %%" % (5858 - 3645, b["cum_actions"], e["ordinal"], e["cum_actions"], need, 100 * (b["cum_actions"] + e["cum_actions"]) / N2))
OFF = 213 # s, clock of 139 behind the PC and 133 (reading pair of 21:54)
for name, f in (("10:02", G / "records" / "ssh139_82_fetch_now.txt"), ("19:42", G / "records" / "ssh139_93_turn_1.txt")):
    q = P(f.read_text(encoding="utf-8").splitlines())[-1]; r = (e["cum_actions"] - q["cum_actions"]) / (e["t_end"] - q["t_end"]); ce[name] = e["t_end"] + left / r + OFF
    say("CERT rate since %s %.2f actions/s, part A ends %s (PC clock)" % (name, r, hm(ce[name])))
# projection
base = []
for l in (G / "records" / "ssh139_21_idle_stdout.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("NOISE_END "): j = json.loads(l[10:]); base.append((sum(j["rows"].values()), j["loop_seconds"]))
s139 = {"fast": max(a / b for a, b in base), "mean": sum(a for a, _ in base) / sum(b for _, b in base), "slow": min(a / b for a, b in base)}
OWN = [("06", "reg_0p1m"), ("08", "reg_0p1m"), ("07", "reg_0p1m"), ("07", "reg_n2_0p01m"), ("06", "reg_n2_0p01m")]; END = {}; COUNT = {}
for case, v0 in s139.items():
    f = v0 / v133["reg_0p1m"]
    for cn, c in ce.items():
        z = END[case, cn] = {}; t = {"139": c, "133": start[run[0]] + rows(*run[0][1:]) / v133[key(run[0][1])] + over}; z[run[0]] = t["133"]; cnt = {"139": 0, "133": len(claimed)}
        for s, a in OWN:
            for g in LOW: t["139"] += rows(a, g) / (v133[key(a)] * f) + over; z[s, a, g] = t["139"]
        for s, a, g in TABLE[len(claimed):]:
            h = min(t, key=t.get); t[h] += rows(a, g) / (v133[key(a)] * (f if h == "139" else 1)) + over; z[s, a, g] = t[h]; cnt[h] += 1
        COUNT[case, cn] = (cnt, f, max(t.values())); say("CASE 139 %s (%.0f rows/s at 0.1 m), certificate rate since %s: 139 takes %d shared rows, 133 %d; all 80 rows end %s" % (case, v0, cn, cnt["139"], cnt["133"], hm(max(t.values()))))
def window(keys):
    x = [max(z[k] for k in keys) for z in END.values()]; return hm(min(x)), hm(max(x)), min(x), max(x)
SETS = [("reg_0p1m", 0.1), ("reg_n2_0p01m", 0.01), ("amp1_0p3m", 0.3), ("amp2_1p0m", 1.0), ("amp3_3p0m", 3.0)]; NAME = {"n1": "N1", "n1b": "N1b", "n2": "N2"}; tsv = []; whole = {}
NASR = "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205"
for s in ("06", "07", "08"):
    for a, m in SETS:
        have = [g for g in SEG if (s, a, g) in seg]; running = [g for g in SEG if (s, a, g) in run]; rest = [g for g in SEG if g not in have and g not in running]
        for g in have: assert (s, a, g) in done
        if rest or running: lo, hi, x, y = window([(s, a, g) for g in rest + running])
        else: lo = hi = hm(max(done[s, a, g] for g in SEG)); x = y = max(done[s, a, g] for g in SEG)
        whole.setdefault(s, []).append((x, y)); shared = sum((s, a, g) in TABLE for g in SEG)
        nas = "%s/s%s_%s_20261212/%s" % (NASR, s, "noise_reg" if a.startswith("reg") else "noise_curves", a); d139 = "/mnt/wd/thsxw/thsxw_mtr_womd%s_139_curves_20261212/%s" % (s, a)
        state = "computed" if not rest and not running else "in progress" if have or running else "queued"
        for k in KIND(a):
            n = sum(R[k, g] for g in have); total = N2 if k == "n2" else N1; assert (n == total) == (state == "computed")
            for g in have: assert seg[s, a, g][0][2]["kinds"][k]["rows"] == R[k, g] and seg[s, a, g][0][2]["amplitude_m"] == m
            tsv.append([s, NAME[k], "%g" % m, "yes", state, len(have), len(running), len(rest), n, total, "%.1f" % (100 * n / total), shared, lo, hi, nas, d139 if not (a == "reg_n2_0p01m" and s == "08") else "-"])
    tsv.append([s, "N2 zero, whole ledger (gate V)", "0", "yes", "not in the plan", 0, 0, 0, 11603, N2, "%.2f" % (100 * 11603 / N2), 0, "-", "-", "only the 32-window check exists", "-"])
    tsv.append([s, "N1/N1b zero, all batches (gate R)", "0", "yes", "not in the plan", 0, 0, 0, 0, N1, "0.0", 0, "-", "-", "-", "-"])
    say("SEED %s every planned noise item ends %s to %s" % (s, hm(max(x for x, _ in whole[s])), hm(max(y for _, y in whole[s]))))
    say("SEED %s registered 0.1 m and 0.01 m end %s to %s" % (s, hm(max(x for x, _ in whole[s][:2])), hm(max(y for _, y in whole[s][:2]))))
hV, hR = N2 / v133["reg_n2_0p01m"] / 3600, N1 / v133["amp"] / 3600
say("COST on 133 per seed: V %.2f h, R %.2f h; three seeds %.1f h on this card; on both cards %.1f to %.1f h" % (hV, hR, 3 * (hV + hR), 3 * (hV + hR) / (1 + s139["fast"] / v133["reg_0p1m"]), 3 * (hV + hR) / (1 + s139["slow"] / v133["reg_0p1m"])))
for case in s139:
    f = COUNT[case, "10:02"][1]; e0, e1 = min(COUNT[case, c][2] for c in ce), max(COUNT[case, c][2] for c in ce); h = 3 * (hV + hR) / (1 + f)
    say("APPENDED 139 %s: R and V of three seeds on both cards %.1f h, end %s to %s" % (case, h, hm(e0 + h * 3600), hm(e1 + h * 3600)))
for s, a, n in (("08", "reg_n2_0p01m", 8),): assert sum(x[0] == s and x[1] == a for x in TABLE) == n
say("TABLE80 " + "; ".join("%s %s %d" % (s, a, sum(x[:2] == (s, a) for x in TABLE)) for s, a in dict.fromkeys(x[:2] for x in TABLE)))
head = "seed item amplitude_m registered state segments_done segments_running segments_left rows_done rows_total percent shared_rows_of_80 end_early end_late location_NAS location_139".split()
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as fo: fo.write("\t".join(head) + "\n" + "".join("\t".join(map(str, r)) + "\n" for r in tsv))
with open(sys.argv[2], "x", encoding="utf-8", newline="\n") as fo: fo.write("\n".join(out) + "\n")
