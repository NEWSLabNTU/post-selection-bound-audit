"""CL999B supplement 04: prod/pb241_job_v4_r2.sh from prod/pb241_job_v4.sh (52597c93, never sent) by exact-once edits:
the INFO line on the writer receipt matched key names with [a-z_]* and so missed h5_limit_bytes (local smoke
records/smoke_supp04_wsl_01.txt); now [a-z0-9_]* on both sides. Header line added. Nothing else changes.
usage: python -I -B make_job241_v4_r2.py V4 V4R2
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '52597c93d4e06d5aede2d90d7029779189849d8b26c9321a928c2882c5fb7d9f':
    print('STOP: v4 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ("#!/bin/bash\n# v4 (CL999B supplement 04;",
     "#!/bin/bash\n# v4_r2 (supersedes pb241_job_v4.sh 52597c93, never sent): the writer-receipt INFO pattern now allows digits in key\n"
     "# names (it missed h5_limit_bytes).\n# v4 (CL999B supplement 04;"),
    ("grep -o '\"[a-z_]*\\(limit\\|reserv\\)[a-z_]*\": *[0-9]*'",
     "grep -o '\"[a-z0-9_]*\\(limit\\|reserv\\)[a-z0-9_]*\": *[0-9]*'"),
]
for old, new in reps:
    if t.count(old) != 1:
        print('STOP: anchor count %d for %r' % (t.count(old), old[:70])); sys.exit(2)
    t = t.replace(old, new)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), out))
