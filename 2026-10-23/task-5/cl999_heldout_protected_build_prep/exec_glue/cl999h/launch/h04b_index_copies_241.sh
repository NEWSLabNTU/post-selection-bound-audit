set -u
umask 077
# CL999H supplement 01 section 2 items 1, 2, 4: indexed copies of the three files with vehicle-day names.
# v2 of h04_index_copies_241.sh (#6773 stopped before any write: in contrasts_theta.json the lists that hold names
# also hold other leaves, so v1's "restore every leaf at a name field path" rule was ambiguous). v2 records the exact
# position (field path with list indices) of every replaced leaf and restores only those positions with the table.
# Reads the private root (no byte changed there); writes only under W/summaries_indexed (must not exist yet).
#   - every file listed in the manifests is checked again against #6759; vehicle-day names must be whole JSON string
#     values (h03, #6771); for each field path that holds names, the kinds of the other leaves there and the list
#     index at which names sit are printed (types and counts only)
#   - index table: all names in the three files, sorted by UTF-8 bytes, numbered from 1; same name, same number
#   - copy: each name leaf becomes its number (a JSON integer); written in the entry's JSON form
#     (sort_keys, separators (',',':'), ensure_ascii False, one final newline) as <name>.indexed
#   - check: the copy read back from disk; at the recorded positions every leaf must be a number in the table and is
#     turned back into its name; the result must equal the original after parsing; the copy is scanned again with
#     the #6759 rules, deciding classes must be 0
#   - the table (index_table.json) stays on 241 and is never printed; only its digest and size are
# Any check that fails: STOP (non-zero exit). Prints counts, digests and field paths; never a name.
# Side check for section 2 item 3 (read only): the leaves of policy.json with a 13+ digit run (#6772) are
# 64-character lower-case hex strings at .../band/bootstrap_index_sha256.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail_kb=$(df -Pk /home | tail -1 | awk '{print $4}')
if [ "$avail_kb" -lt 104857600 ]; then echo "STOP: less than 100 GiB free on /home"; exit 3; fi
W=/home/thsxw/cl999_ho7b_decision
P=$W/label_join_7b_release_20261209_coverage_r2/private_once
D=$W/summaries_indexed
if [ -e "$D" ]; then echo "STOP: $D already exists"; exit 3; fi
/usr/bin/python3 -I -B - "$P" "$D" <<'PY'
import collections, hashlib, json, os, re, stat, sys

P, D = sys.argv[1:3]
WANT = {'registered_manifest.json': 'bb1b2c325db977609114322f406c63988f1460f6bc0a412a11812d6491b689eb',
        'supplementary_manifest.json': 'e91f8501a68c6c736d339e359df965161d8fb9691eedc7fa2c5d2b35730dec48'}
HIT = ('registered/contrasts_theta.json', 'registered/displacement_v11.json', 'registered/theta_descriptors.json')
DAY = re.compile(r'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+')
DAYFULL = re.compile(r'^[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+$')
PAT = (('ts16', rb'(?<![0-9.])[0-9]{16}(?![0-9])', True),
       ('rec', rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+', True),
       ('day', rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+', True),
       ('veh', rb'veh-[0-9]', True),
       ('wkey', rb'\|[0-9]{16}\|', True),
       ('frac16', rb'(?<=\.)[0-9]{16,}', False),
       ('int13', rb'(?<![0-9.])[0-9]{13,}(?![0-9])', False))
PAT = [(n, re.compile(p), d) for n, p, d in PAT]
SCRUB = [re.compile(p) for p in (r'(?<![0-9.])[0-9]{13,}(?![0-9])', r'[0-9]{4}\.[0-9]{2}\.[0-9]{2}[0-9._]*_veh-[0-9]+',
                                 r'veh-[0-9]+', r'\|[0-9]{16}\|')]


def mask(s):
    for rx in SCRUB:
        s = rx.sub('<X>', s)
    return s


def stop(why):
    print('STOP: %s' % why)
    sys.exit(3)


def read_regular(rel):
    path = os.path.join(P, rel)
    if not stat.S_ISREG(os.lstat(path).st_mode):
        stop('not a regular file')
    with open(path, 'rb') as f:
        return f.read()


def dump(v):
    return (json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def leaves(v, path='', pos=()):
    """yield (field path with [] for list positions, exact position tuple, container, key or index, leaf)."""
    if isinstance(v, dict):
        for k in list(v):
            if DAY.search(k):
                stop('a vehicle-day name in a key')
            x = v[k]
            if isinstance(x, (dict, list)):
                yield from leaves(x, path + '/' + k, pos + (k,))
            else:
                yield path + '/' + k, pos + (k,), v, k, x
    elif isinstance(v, list):
        for i, x in enumerate(v):
            if isinstance(x, (dict, list)):
                yield from leaves(x, path + '/[]', pos + (i,))
            else:
                yield path + '/[]', pos + (i,), v, i, x


def kind(x):
    if isinstance(x, str):
        return 'name' if DAYFULL.match(x) else 'other_str'
    return type(x).__name__


listed = {}
for name, want in sorted(WANT.items()):
    raw = read_regular(name)
    if sha(raw) != want:
        stop('manifest %s changed since #6759' % name)
    listed.update(json.loads(raw.decode('utf-8')))
for rel, want in sorted(listed.items()):
    if sha(read_regular(rel)) != want:
        stop('a listed file changed since #6759')
print('manifests and %d listed files: digests equal #6759' % len(listed))

orig, union = {}, set()
for rel in HIT:
    raw = read_regular(rel)
    if dump(json.loads(raw.decode('utf-8'))) != raw:
        stop('%s does not re-dump to its own bytes' % rel)
    body = json.loads(raw.decode('utf-8'))
    orig[rel] = raw
    paths = set()
    for p, _, _, _, x in leaves(body):
        if isinstance(x, str) and DAY.search(x):
            if not DAYFULL.match(x):
                stop('a vehicle-day name inside a longer string in %s' % rel)
            paths.add(p)
            union.add(x)
    print('SHAPE %s' % rel)
    for p in sorted(paths):
        kinds = collections.Counter(kind(x) for q, _, _, _, x in leaves(body) if q == p)
        where = collections.Counter(pos[-1] for q, pos, _, _, x in leaves(body)
                                    if q == p and isinstance(x, str) and DAYFULL.match(x))
        print('  PATH %s leaves %s; names at list index %s' % (
            mask(p), ' '.join('%s=%d' % kv for kv in sorted(kinds.items())),
            ' '.join('%s:%d' % kv for kv in sorted(where.items(), key=lambda kv: str(kv[0])))))
table = {n: i + 1 for i, n in enumerate(sorted(union, key=lambda s: s.encode('utf-8')))}
back = {i: n for n, i in table.items()}
print('index table: %d names, numbered 1..%d by UTF-8 byte order' % (len(table), len(table)))

os.mkdir(D, 0o700)
tbl = (json.dumps(table, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n').encode('utf-8')
with open(os.path.join(D, 'index_table.json'), 'xb') as f:
    f.write(tbl)
os.chmod(os.path.join(D, 'index_table.json'), 0o600)
print('WROTE index_table.json bytes %d sha256 %s (stays on 241)' % (len(tbl), sha(tbl)))

bad = 0
for rel in HIT:
    raw = orig[rel]
    copy = json.loads(raw.decode('utf-8'))
    per, done = collections.Counter(), set()
    for p, pos, box, k, x in list(leaves(copy)):
        if isinstance(x, str) and DAYFULL.match(x):
            box[k] = table[x]
            per[p] += 1
            done.add(pos)
    data = dump(copy)
    out = os.path.join(D, os.path.basename(rel) + '.indexed')
    with open(out, 'xb') as f:
        f.write(data)
    os.chmod(out, 0o600)
    with open(out, 'rb') as f:
        disk = f.read()
    again = json.loads(disk.decode('utf-8'))
    n_back = 0
    for p, pos, box, k, x in list(leaves(again)):
        if pos in done:
            if not (isinstance(x, int) and not isinstance(x, bool) and x in back):
                stop('copy holds a non-number at a replaced position')
            box[k] = back[x]
            n_back += 1
    equal = again == json.loads(raw.decode('utf-8'))
    c = {n: len(rx.findall(disk)) for n, rx, _ in PAT}
    dec = sum(c[n] for n, _, d in PAT if d)
    bad += (not equal) or dec != 0 or n_back != len(done) or disk != data
    print('COPY %s.indexed bytes %d sha256 %s replaced %d restored %d restored_equals_original %s' % (
        os.path.basename(rel), len(disk), sha(disk), len(done), n_back, 'YES' if equal else 'NO'))
    print('  SCAN %s deciding_total %d %s' % (' '.join('%s=%d' % (n, c[n]) for n, _, _ in PAT), dec,
                                               'ZERO' if dec == 0 else 'HIT'))
    for p in sorted(per):
        print('  PATH %s replaced %d' % (mask(p), per[p]))
if bad:
    stop('a copy check failed')

pol = json.loads(read_regular('registered/policy.json').decode('utf-8'))
HEX = re.compile(r'^[0-9a-f]{64}$')
INT13 = re.compile(r'(?<![0-9.])[0-9]{13,}(?![0-9])')
n13 = hexok = 0
for p, _, _, _, x in leaves(pol):
    if isinstance(x, str) and INT13.search(x):
        n13 += 1
        hexok += bool(HEX.match(x)) and p.endswith('/band/bootstrap_index_sha256')
print('POLICY leaves with a 13+ digit run %d; of them 64-hex strings at .../band/bootstrap_index_sha256 %d' % (n13, hexok))
print('DONE all checks passed')
PY
rc=$?
echo "python rc $rc"
ls -la "$D" 2>/dev/null | sed 1d
echo "== end $(date '+%F %T %z')"
