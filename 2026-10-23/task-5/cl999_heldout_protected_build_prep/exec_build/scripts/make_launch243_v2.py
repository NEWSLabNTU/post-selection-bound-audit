"""CL999B supplement 02: prod/launch_243_v2.sh.in from prod/launch_243.sh.in (e8d2b7cd) by exact-once edits.
usage: python -I -B make_launch243_v2.py V1 V2
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != 'e8d2b7cdbf18288d2f2980426e7d6f122455da2334027df534229dd63f0f2550':
    print('STOP: v1 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ("#!/bin/bash\n",
     "#!/bin/bash\n# v2 (CL999B supplement 02; supersedes launch_243.sh.in e8d2b7cd): the list is not in the payload. A fresh root may\n"
     "# already hold transfer/ only (key pair made on 243 by an earlier call; the private key never leaves 243); the payload\n"
     "# carries list.enc and listkey.enc, which pb_list_decrypt.sh turns into inputs/list.csv before the digest check, so the\n"
     "# list bytes enter no request, payload or console. Each status section is filtered on its own, so a dropped line can be\n"
     "# attributed to its section (item 9).\n"),
    ("  if [ -e \"$R\" ] || [ -L \"$R\" ]; then echo \"STOP: $R exists\"; exit 4; fi\n  mkdir -p \"$I\" || { echo \"STOP: mkdir\"; exit 4; }\n__PAYLOAD__\n",
     "  if [ -L \"$R\" ] || { [ -e \"$R\" ] && [ \"$(ls -A \"$R\")\" != transfer ]; }; then echo \"STOP: $R holds more than transfer/\"; exit 4; fi\n"
     "  [ -s \"$R/transfer/key.pem\" ] || { echo \"STOP: no transfer key on this host\"; exit 4; }\n"
     "  mkdir -p \"$I\" || { echo \"STOP: mkdir\"; exit 4; }\n__PAYLOAD__\n"
     "  bash \"$I/pb_list_decrypt.sh\" \"$R/transfer/key.pem\" \"$I/listkey.enc\" \"$I/list.enc\" \"$I/list.csv\" || { echo \"STOP: list decryption\"; exit 5; }\n"),
    ("{ echo \"== after ${WAIT}s: markers\"; ls \"$J\" | grep -E '\\.done$|\\.rc$|job_end|job_stopped' | tr '\\n' ' '; echo\n"
     "  for f in job_stopped_at.txt params.txt resume.txt pre.out list.out allow.out",
     "{ echo \"== after ${WAIT}s: markers\"; ls \"$J\" | grep -E '\\.done$|\\.rc$|job_end|job_stopped' | tr '\\n' ' '; echo; } 2>&1 | fm\n"
     "{ for f in job_stopped_at.txt params.txt resume.txt pre.out list.out overlap20.out allow.out"),
    ("sums.out delchk.out maps_after.out newer_after.txt controls.out job_end.txt; do\n    [ -s \"$J/$f\" ] && { echo \"-- $f\"; tail -30 \"$J/$f\"; }; done\n"
     "  for f in taskb.err taskd.err readers.err; do [ -s \"$J/$f\" ] && { echo \"-- tail $f\"; tail -8 \"$J/$f\"; }; done\n"
     "  echo \"-- job process\"; ps -o pid,etime,ni,args -p \"$(cat \"$J/job.pid\")\" 2>&1 | cut -c1-120\n"
     "  echo \"-- du\"; du -sb \"$R\" 2>&1; df -B1 /mnt/disk1; } 2>&1 | fm\n",
     "sums.out receipt243.out delchk.out maps_after.out newer_after.txt controls.out job_end.txt; do\n"
     "    [ -s \"$J/$f\" ] && { echo \"-- $f\"; tail -30 \"$J/$f\" | fm; }; done\n"
     "  for f in taskb.err taskd.err readers.err; do [ -s \"$J/$f\" ] && { echo \"-- tail $f\"; tail -8 \"$J/$f\" | fm; }; done\n"
     "  echo \"-- job process\"; ps -o pid,etime,ni,args -p \"$(cat \"$J/job.pid\")\" 2>&1 | cut -c1-120 | fm\n"
     "  echo \"-- du\"; { du -sb \"$R\" 2>&1; df -B1 /mnt/disk1; } | fm; } 2>&1 | fm\n"),
]
for o, n in reps:
    if t.count(o) != 1:
        print('STOP: not exactly once: %r' % o[:70]); sys.exit(2)
    t = t.replace(o, n)
with open(out, 'x', encoding='utf-8', newline='') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), os.path.basename(out)))
