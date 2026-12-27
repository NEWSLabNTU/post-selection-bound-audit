"""Two side figures for the report of 12-13 evening. (1) the curves rows of the shared table on 133 alone, at the measured speed, from the start of the segment now running;
(2) free card memory of 139 once the certificate process is gone (its own use from the 17:18 snapshot). usage: bounds_r1.py OUT"""
import datetime, json, re, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent; R = G / "records"; TZ = datetime.timezone(datetime.timedelta(hours=8)); rows = {}
for p in ("ssh139_21_idle_stdout.txt", "ssh133_26_idle_stdout.txt"):
    for l in (R / p).read_text(encoding="utf-8").splitlines():
        if l.startswith("NOISE_END "): j = json.loads(l[10:]); rows["seg_%04d_%04d" % tuple(j["range"])] = j["rows"]["n1"] + j["rows"]["n1b"]
t = (R / "ssh133_92_turn_4.txt").read_text(encoding="utf-8"); m = re.search(r"SQ_COMPUTED shared 07 amp1_0p3m seg_0000_0750 loop_seconds: ([0-9.]+)", t); speed = rows["seg_0000_0750"] / float(m.group(1))
st = datetime.datetime.fromisoformat(re.search(r"(\S+) SQ_SEGMENT_START shared 07 amp1_0p3m seg_0750_1500", t).group(1).split(":", 1)[1])
table = [l.split() for l in (G / "share_s34" / "SHARE_TABLE.txt").read_text().splitlines() if l.strip()]; left = [g for s, a, g in table if a.startswith("amp")][1:]; assert len(left) == 71
sec = sum(rows[g] / speed + 19 for g in left) + 2 * 45
out = ["ALONE_133 curve segments left %d, rows %d, speed %.1f rows/s, end %s" % (len(left), sum(rows[g] for g in left), speed, (st + datetime.timedelta(seconds=sec)).strftime("%m-%d %H:%M"))]
a = (R / "ssh139_93_turn_1.txt").read_text(encoding="utf-8"); free = int(re.search(r"^\d+ MiB, (\d+) MiB", a, re.M).group(1))
own = int(re.findall(r"^APP\s+(\d+) MiB own production_s08.py certificate_part", (R / "ssh139_83_fetch_1_1.txt").read_text(encoding="utf-8"), re.M)[-1])
out.append("CARD_139 free now %d MiB, certificate process %d MiB, free without it %d MiB, gate 12288 MiB, margin %d MiB" % (free, own, free + own, free + own - 12288))
print("\n".join(out)); Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
