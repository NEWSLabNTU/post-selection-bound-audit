# CL447 watch v8 preparation, note 02 A1: read-only diagnostic on 243; prints raw values, judges nothing, writes no file.
# Reads: this task's driver code file (hash), this task's driver stdout logs (one level, named pattern), our driver process line.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
S=/mnt/disk1/thsxw/cl447_wayformer_h5
sha256sum $S/code/wf_driver_v3g.py $S/inputs/wf_config_v5g.json 2>&1
ps -eo pid,lstart,args | grep -F "wf_driver_v3g.py run" | grep -v grep | cut -c1-260
cat $S/runtime/driver-run-*.stdout.log | python3 -B -c '
import sys, json
rows = []
bad = 0
for line in sys.stdin:
    try:
        d = json.loads(line)
    except ValueError:
        bad += 1
        continue
    e, role, step = d.get("event"), d.get("role"), d.get("step")
    if (e in ("shell_start", "shell_end") and role in ("WRITE", "EXPECT")) or (e == "step" and step in ("write_accept", "serial_lock_acquired")):
        rows.append(d)
rows.sort(key=lambda d: d.get("t_ns", 0))
print("unparsed_lines", bad)
last = {}
for d in rows:
    b, e, role, step = d.get("batch", "")[-4:], d.get("event"), d.get("role"), d.get("step")
    print("ROW", d.get("t"), d.get("t_ns"), b, e, role or step, "rc=%s" % d.get("returncode"), "ok=%s" % d.get("ok"), "attempt=%s" % d.get("attempt"))
    if e == "shell_end" and role == "WRITE":
        last[b] = d
    if e == "shell_start" and role == "EXPECT" and b in last:
        w = last.pop(b)
        print("GAP", b, "write_rc=%s" % w.get("returncode"), "write_end", w.get("t"), "expect_start", d.get("t"), "seconds=%.1f" % ((d.get("t_ns", 0) - w.get("t_ns", 0)) / 1e9))
'
