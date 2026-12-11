set -u
umask 077
# CL999H supplement 01, second version of the policy.json part of h03_shape_241.sh (read only; nothing written).
# h03 looked only at JSON integers and found none; the 3 int13 hits of #6759 must sit in floats, strings or keys.
# This walks every key and leaf and reports, for each run of 13+ digits not after a decimal point (the #6759 int13
# rule applied to the leaf's JSON text), the key path, the leaf type and the digit length. Never the value.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
P=/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once
/usr/bin/python3 -I -B - "$P" <<'PY'
import hashlib, json, os, re, stat, sys

P = sys.argv[1]
SHA = '3dcf5451993a9368853fde1ae4437377ae2f272544b11b909133a2b2af66eec1'
INT13 = re.compile(r'(?<![0-9.])[0-9]{13,}(?![0-9])')
SCRUB = [re.compile(p) for p in (r'(?<![0-9.])[0-9]{13,}(?![0-9])', r'[0-9]{4}\.[0-9]{2}\.[0-9]{2}[0-9._]*_veh-[0-9]+',
                                 r'veh-[0-9]+', r'\|[0-9]{16}\|')]


def mask(s):
    for rx in SCRUB:
        s = rx.sub('<X>', s)
    return s


path = os.path.join(P, 'registered/policy.json')
if not stat.S_ISREG(os.lstat(path).st_mode):
    raise SystemExit('STOP: not a regular file')
raw = open(path, 'rb').read()
got = hashlib.sha256(raw).hexdigest()
print('policy.json %s' % ('MATCH' if got == SHA else 'MISMATCH'))
if got != SHA:
    raise SystemExit('STOP: policy.json changed since #6759')
print('int13 runs in the raw bytes %d' % len(INT13.findall(raw.decode('utf-8'))))
hits = []


def text(v):
    return json.dumps(v, ensure_ascii=False, allow_nan=False)


def walk(v, p):
    if isinstance(v, dict):
        for k, x in v.items():
            for m in INT13.findall(text(k)):
                hits.append((p + '/<key>', 'key', len(m)))
            walk(x, p + '/' + k)
    elif isinstance(v, list):
        for x in v:
            walk(x, p + '/[]')
    else:
        for m in INT13.findall(text(v)):
            hits.append((p, type(v).__name__, len(m)))


walk(json.loads(raw.decode('utf-8')), '')
for p, t, n in hits:
    print('INT13 path %s type %s digits %d' % (mask(p) or '/', t, n))
print('INT13 located %d' % len(hits))
PY
echo "python rc $?"
echo "== end $(date '+%F %T %z')"
