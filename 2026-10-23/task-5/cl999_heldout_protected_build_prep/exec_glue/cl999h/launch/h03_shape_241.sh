set -u
umask 077
# CL999H supplement 01, before any write (read only; nothing written on 241). Counts, lengths and key paths only;
# never a value or a vehicle-day name.
#   1. both manifests and all 25 listed files against the digests of #6759 (any change: STOP)
#   2. for the three files with vehicle-day names: per field path (dict keys joined by '/', list positions as []),
#      how many names, how many distinct; how many names are a whole JSON string value vs inside a longer string
#      or a key; distinct names over the three files together
#   3. policy.json: the key path of every integer of 13+ digits (path only)
#   4. for every listed file: does json.dumps(json.loads(bytes)) in the entry's form give back the same bytes
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
P=/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once
/usr/bin/python3 -I -B - "$P" <<'PY'
import collections, hashlib, json, os, re, stat, sys

P = sys.argv[1]
WANT = {'registered_manifest.json': 'bb1b2c325db977609114322f406c63988f1460f6bc0a412a11812d6491b689eb',
        'supplementary_manifest.json': 'e91f8501a68c6c736d339e359df965161d8fb9691eedc7fa2c5d2b35730dec48'}
HIT = ('registered/contrasts_theta.json', 'registered/displacement_v11.json', 'registered/theta_descriptors.json')
DAY = re.compile(r'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+')
DAYFULL = re.compile(r'^[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+$')
SCRUB = [re.compile(p) for p in (r'(?<![0-9.])[0-9]{13,}(?![0-9])', r'[0-9]{4}\.[0-9]{2}\.[0-9]{2}[0-9._]*_veh-[0-9]+',
                                 r'veh-[0-9]+', r'\|[0-9]{16}\|')]


def mask(s):
    for rx in SCRUB:
        s = rx.sub('<X>', s)
    return s


def read_regular(rel):
    path = os.path.join(P, rel)
    if not stat.S_ISREG(os.lstat(path).st_mode):
        raise SystemExit('STOP: not a regular file')
    with open(path, 'rb') as f:
        return f.read()


def dump(v):
    return (json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')


def walk(v, path, visit):
    if isinstance(v, dict):
        for k, x in v.items():
            visit('key', path, k)
            walk(x, path + '/' + k, visit)
    elif isinstance(v, list):
        for x in v:
            walk(x, path + '/[]', visit)
    else:
        visit('leaf', path, v)


listed = {}
for name, want in sorted(WANT.items()):
    raw = read_regular(name)
    got = hashlib.sha256(raw).hexdigest()
    print('MANIFEST %s %s' % (name, 'MATCH' if got == want else 'MISMATCH'))
    if got != want:
        raise SystemExit('STOP: manifest changed since #6759')
    listed.update(json.loads(raw.decode('utf-8')))
bad = 0
data = {}
for rel, sha in sorted(listed.items()):
    b = read_regular(rel)
    bad += hashlib.sha256(b).hexdigest() != sha
    data[rel] = b
print('FILES %d digest mismatches %d' % (len(data), bad))
if bad:
    raise SystemExit('STOP: a file changed since #6759')

union = set()
for rel in HIT:
    body = json.loads(data[rel].decode('utf-8'))
    per = collections.OrderedDict()
    kind = collections.Counter()

    def visit(what, path, v):
        if not isinstance(v, str):
            return
        found = DAY.findall(v)
        if not found:
            return
        if what == 'key':
            kind['in_key'] += len(found)
        elif DAYFULL.match(v):
            kind['whole_string'] += 1
        else:
            kind['inside_longer_string'] += len(found)
        c = per.setdefault(path, [0, set()])
        c[0] += len(found)
        c[1].update(found)
        union.update(found)

    walk(body, '', visit)
    print('HITFILE %s whole_string %d inside_longer_string %d in_key %d' % (
        rel, kind['whole_string'], kind['inside_longer_string'], kind['in_key']))
    for path, (n, s) in per.items():
        print('  PATH %s names %d distinct %d' % (mask(path) or '/', n, len(s)))
print('UNION distinct names over the three files %d' % len(union))

body = json.loads(data['registered/policy.json'].decode('utf-8'))
paths = []


def visit_int(what, path, v):
    if what == 'leaf' and isinstance(v, int) and not isinstance(v, bool) and abs(v) >= 10 ** 12:
        paths.append((path, len(str(abs(v)))))


walk(body, '', visit_int)
for path, n in paths:
    print('POLICY_INT path %s digits %d' % (mask(path) or '/', n))
print('POLICY_INT count %d' % len(paths))

same = sum(dump(json.loads(b.decode('utf-8'))) == b for b in data.values())
print('REDUMP identical %d of %d' % (same, len(data)))
PY
echo "python rc $?"
echo "== end $(date '+%F %T %z')"
