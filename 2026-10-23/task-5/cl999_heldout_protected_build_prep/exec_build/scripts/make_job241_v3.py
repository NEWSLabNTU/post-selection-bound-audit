"""CL999B supplement 03 item 2: prod/pb241_job_v3.sh from prod/pb241_job_v2.sh (c6a18135) by exact-once edits:
done_or_partial keeps the stage name for its stop message (it used the first output path after shift). Nothing else.
usage: python -I -B make_job241_v3.py V2 V3
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != 'c6a181353923e84219e575b7ee93a097e0bbd0712ba3bd38e8170a9033b534c7':
    print('STOP: v2 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ("#!/bin/bash\n# v2 (CL999B supplement 02;",
     "#!/bin/bash\n# v3 (CL999B supplement 03; supersedes pb241_job_v2.sh c6a18135): done_or_partial names the stage in its stop\n"
     "# message (it used the first output path); nothing else changed.\n"
     "# v2 (CL999B supplement 02;"),
    ('  local p; shift; for p in "$@"; do [ -e "$p" ] && stopat "partial_$1: $p exists without $1.done"; done; return 0; }\n',
     '  local s=$1 p; shift; for p in "$@"; do [ -e "$p" ] && stopat "partial_$s: $p exists without $s.done"; done; return 0; }\n'),
]
for old, new in reps:
    if t.count(old) != 1:
        print('STOP: anchor count %d for %r' % (t.count(old), old[:70])); sys.exit(2)
    t = t.replace(old, new)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), out))
