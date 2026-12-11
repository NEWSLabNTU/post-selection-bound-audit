"""CL851 r4 pre-send probes. Reads only PACKET r4 and APPENDIX A r2 (dispatch access list).
New file (r3 probe kept). Presence checks print the matching line itself, so a false OK is visible
(lesson from the r3 probe). Usage: python -I check_packet_cl851_r4.py <cl851 dir>"""
import hashlib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(sys.argv[1])
pk = (D / "PACKET_CL851_REV12_CAPACITY_r4.md").read_bytes()
ap = (D / "APPENDIX_A_CL851_r2.md").read_bytes()
res = []


def check(label, obs, exp, show=None):
    res.append(obs == exp)
    print(f"{'OK  ' if obs == exp else 'DIFF'} {label} | observed {obs!r} | expected {exp!r}" + (f" | evidence {show!r}" if show else ""))


check("packet r4 sha", hashlib.sha256(pk).hexdigest(), "d39614e69665ee70bcd81bebb10d2009f3c2fb587847c451b06c13c86d98bddc")
check("appendix r2 sha", hashlib.sha256(ap).hexdigest(), "dbb896438ae08a09e8153f3634bcece85623e434ff8fd71e5e90b2fbe7136a8f")
a = ap.decode("utf-8")
lines = a.splitlines()

# per-file sections: numbered lines contiguous 1..N and N equals stated count
sections = [(i, m) for i, l in enumerate(lines) for m in [re.match(r"^## (\S+?)（(\d+) 行，SHA-256 ([0-9a-f]{64})）", l)] if m]
for idx, (start, m) in enumerate(sections):
    end = sections[idx + 1][0] if idx + 1 < len(sections) else len(lines)
    nums = [int(x.group(1)) for l in lines[start:end] for x in [re.match(r"^\s*(\d+)  ", l)] if x]
    check(f"{m.group(1)} numbered lines 1..{m.group(2)} contiguous", nums == list(range(1, int(m.group(2)) + 1)), True,
          show=f"first {nums[:1]} last {nums[-1:]} count {len(nums)}")

# G1-G5 definitions present (print the defining line)
for g, name in [("G1", "write_json"), ("G2", "Access"), ("G3", "persist_raw_gains"), ("G4", "cross_transaction"),
                ("G5", "FileJournal"), ("G5", "validate_ack"), ("minor", "save_new"), ("minor", "recover_role_result"),
                ("minor", "no_role_attempt"), ("minor", "startup_lock"), ("minor", "reconcile_launch"), ("minor", "starter_present")]:
    hit = [l.strip() for l in lines if re.match(r"^\s*\d+\s+(def|class)\s+" + name + r"\b", l)]
    check(f"{g} definition of {name} present", bool(hit), True, show=hit[:2])

# G4: main flow after line 1062 of cl286_truth.py
t_end = sections[1][0]
check("G4 truth.py lines 1063.. present", any(re.match(r"^\s*1063  ", l) for l in lines[:t_end]), True)

# G6/G7 config values (print matching config lines)
cfg_start = next(i for i, l in enumerate(lines) if l.startswith("## config.json"))
cfg = lines[cfg_start:cfg_start + 80]
for key, val in [("free_bytes", "1000000000000"), ("free_bytes", "80000000000"), ("2915", "2915")]:
    hit = [l.strip() for l in cfg if key in l and val in l]
    check(f"config shows {key} {val}", bool(hit), True, show=hit[:2])
check("properties text present", "性质 2（读完的访问留得住，有上限）" in a and "F4c" in a, True)
p = pk.decode("utf-8")
check("packet states run/data same filesystem not verified", "是否同一个文件系统，本材料没有核实" in p, True)
check("packet gives A payload estimate 9.4 MB", "9.4 MB" in p, True)
print(f"SUMMARY checks {len(res)} ok {sum(res)} diff {len(res) - sum(res)}")
