"""CL999B supplement 02: prod/launch_241_v3.sh.in from prod/launch_241_v2.sh.in (65f4846c) by exact-once edits.
usage: python -I -B make_launch241_v3.py V2 V3
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '65f4846c10b5437d473da96dd2cc3054548200d5bfceb78cd2200582bc7d46c6':
    print('STOP: v2 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ("#!/bin/bash\n",
     "#!/bin/bash\n# v3 (CL999B supplement 02; supersedes launch_241_v2.sh.in 65f4846c): __EXTRA_ENV__ line after WAIT (root, 243 source,\n"
     "# rehearsal hooks); job file inputs/pb241_job.sh is pb241_job_v2.sh; status also prints mcheck.out, receipt.out and\n"
     "# receipt_check.out (receipt.out whole: digests, integers and host only).\n"),
    ("WAIT=__WAIT__\n", "WAIT=__WAIT__\n__EXTRA_ENV__\n"),
    ("  for f in job_stopped_at.txt params.txt resume.txt pre.out plan.out c0.out",
     "  [ -s \"$J/receipt.out\" ] && { echo \"-- receipt.out\"; cat \"$J/receipt.out\"; }\n"
     "  for f in job_stopped_at.txt params.txt resume.txt pre.out plan.out mcheck.out receipt_check.out c0.out"),
]
for o, n in reps:
    if t.count(o) != 1:
        print('STOP: not exactly once: %r' % o[:70]); sys.exit(2)
    t = t.replace(o, n)
with open(out, 'x', encoding='utf-8', newline='') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), os.path.basename(out)))
