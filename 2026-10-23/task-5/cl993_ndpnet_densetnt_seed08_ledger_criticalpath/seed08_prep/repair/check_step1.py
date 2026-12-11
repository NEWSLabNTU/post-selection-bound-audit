"""INCIDENT_WSL_HOME_01 repair, check of step 1 (reads the saved listing only).

Usage: python -B check_step1.py <step1 listing file>

PASS only if every entry under /home/thsxw, /mnt/renegade and /opt/standin
  - is owned by root:root (setup_tree.sh ran as root),
  - has ctime at or after 2026-12-07 19:35:39 +08:00 (first case start, cases_01/c01/driver.log),
  - is not a symlink, and no mount point is at or under the three roots,
  - and find reported no error line.
Paths outside the set that setup_tree.sh (b6f03cf3...) lines 17-38 builds are listed as UNEXPECTED (not a fail by
themselves; they are shown for a look). The newest ctime is printed so a write after the rehearsal would show.
"""
import sys
from datetime import datetime, timezone, timedelta

T0 = datetime(2026, 12, 7, 19, 35, 39, tzinfo=timezone(timedelta(hours=8))).timestamp()
R = "/home/thsxw/ndpnet_womd_prep_20261202"
C = "/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final"
S = "/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store"
D = "/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007"
V = "/home/thsxw/cl820/cl823/venv/bin"
MADE_DIRS = [R + "/two_seed_launcher", R + "/ndpnet/formal", R + "/deps", R + "/formal_06_07/20261007", C, S,
             D + "/formal_20261007", V, "/opt/standin/bin"]
FILES = {R + "/two_seed_launcher/train_seed.py", R + "/ndpnet/formal/train_womd.py", R + "/ndpnet/formal/womd_data.py",
         R + "/full_build_receipt.json", C + "/order_20261008.jsonl", D + "/formal_20261007/last.pt",
         "/opt/standin/bin/nvidia-smi", V + "/python", "/opt/standin/train_seed.py", "/opt/standin/run_serial.sh",
         "/opt/standin/pre_ok.sh", "/opt/standin/pre_slow.sh", R + "/formal_06_07/identity.log",
         R + "/formal_06_07/supervisor.log", R + "/formal_06_07/20261007.log", D + "/formal_20261007.log",
         D + "/formal_supervisor.launch.json"}
ROOTS = ("/home/thsxw", "/mnt/renegade", "/opt/standin")


def expected_dirs():
    out = set(ROOTS)
    for d in MADE_DIRS:
        parts = d.split("/")
        for i in range(2, len(parts) + 1):
            p = "/".join(parts[:i])
            if any(p == r or p.startswith(r + "/") for r in ROOTS):
                out.add(p)
    return out


def main():
    text = open(sys.argv[1], encoding="utf-8", errors="backslashreplace").read().splitlines()
    problems = []
    if "FIND_BEGIN" not in text or "FIND_END" not in text or "STEP1_DONE" not in text:
        print("RESULT FAIL listing incomplete")
        return 1
    body = text[text.index("FIND_BEGIN") + 1:text.index("FIND_END")]
    mounts = text[text.index("MOUNTS_UNDER_BEGIN") + 1:text.index("MOUNTS_UNDER_END")]
    for m in mounts:
        problems.append("MOUNT_UNDER " + m)
    for line in text:
        if line.startswith("MOUNTPOINT yes"):
            problems.append(line)
    edirs = expected_dirs()
    n = 0
    newest = (0.0, "")
    unexpected = []
    counts = {}
    for line in body:
        f = line.split("\t")
        if len(f) != 9 or f[0] != "F":
            problems.append("FIND_ERROR " + line)
            continue
        n += 1
        _, typ, owner, mode, size, mt, ct, path, link = f
        counts[typ] = counts.get(typ, 0) + 1
        ctime = float(ct)
        if ctime > newest[0]:
            newest = (ctime, path)
        if owner != "root:root":
            problems.append("OWNER %s %s" % (owner, path))
        if ctime < T0:
            problems.append("CTIME_BEFORE_19:35:39 %s %s" % (ct, path))
        if typ == "l":
            problems.append("SYMLINK %s -> %s" % (path, link))
        ok = (typ == "d" and path in edirs) or (typ == "f" and (path in FILES or (path.startswith(S + "/") and path.endswith(".sqlite") and path.count("/") == S.count("/") + 1)))
        if not ok:
            unexpected.append("%s %s %s" % (typ, size, path))
    missing = sorted(p for p in FILES if not any(("\t" + p + "\t") in ("\t" + l + "\t") for l in body))
    print("ENTRIES %d by type %s" % (n, counts))
    print("NEWEST_CTIME %s %s" % (datetime.fromtimestamp(newest[0], timezone(timedelta(hours=8))).isoformat(), newest[1]))
    print("UNEXPECTED %d" % len(unexpected))
    for u in unexpected:
        print("  " + u)
    print("EXPECTED_FILES_MISSING %d" % len(missing))
    for m in missing:
        print("  " + m)
    print("PROBLEMS %d" % len(problems))
    for p in problems:
        print("  " + p)
    print("RESULT " + ("PASS" if not problems else "FAIL"))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
