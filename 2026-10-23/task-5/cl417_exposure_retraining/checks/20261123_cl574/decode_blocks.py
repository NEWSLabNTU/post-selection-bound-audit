"""CL574: decode the 19 encoded files of the approved M_Y arm script into a new local folder, so that its code can be read by line number.
Reads one named file only (package_my/start_241_my_cl526.sh, fd95500e...).  Writes only under OUT_DIR, which must not exist.  Sends nothing.

usage: python -I -B decode_blocks.py OUT_DIR"""
import base64, hashlib, os, re, sys

START = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/package_my/start_241_my_cl526.sh'
START_SHA = 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119'
out = sys.argv[1]
with open(START, 'rb') as f:
    data = f.read()
if hashlib.sha256(data).hexdigest() != START_SHA:
    sys.exit('STOP: start script SHA')
os.mkdir(out)
lines = data.decode('utf-8').split('\n')
head = re.compile(r'^base64 -d > "\$DDIR/([A-Za-z0-9_./-]+)" <<\'B64_EOF\'$')
n = 0
i = 0
while i < len(lines):
    m = head.match(lines[i])
    if not m:
        i += 1
        continue
    name, first = m.group(1), i + 1
    j = first
    while lines[j] != 'B64_EOF':
        j += 1
    body = base64.b64decode(''.join(lines[first:j]), validate=True)
    path = os.path.join(out, *name.split('/'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(body)
    n += 1
    print('%s  %s  start:%d-%d' % (hashlib.sha256(body).hexdigest(), name, i + 1, j + 1))
    i = j + 1
print('decoded=%d' % n)
sys.exit(0 if n == 19 else 3)
