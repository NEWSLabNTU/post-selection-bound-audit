set -eu
# Research 11, 241, READ-ONLY. Owner ruling OWNER_RULING_K6_A03_STAGES_20261219.txt: open exactly one file of the
# closed a02 attempt, restricted/first-stages (stage names and nanoseconds). The folder is not listed and no other
# file in it is opened. Nothing is written, started or stopped.
date -Is
/usr/bin/python3 -IBS - <<'PY'
import hashlib, json, os, stat
p = '/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02/restricted/first-stages'
assert os.path.realpath(p) == p
f = os.open(p, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
try:
    s = os.fstat(f)
    assert stat.S_ISREG(s.st_mode) and s.st_uid == os.getuid() and s.st_nlink == 1 and 0 < s.st_size < 8192
    b = os.read(f, 8193)
    assert len(b) == s.st_size and os.fstat(f).st_mtime_ns == s.st_mtime_ns
finally:
    os.close(f)
x = json.loads(b)
print('bytes', len(b), 'sha256', hashlib.sha256(b).hexdigest(), 'mtime', s.st_mtime)
print('keys', sorted(x))
assert set(x) == {'pid', 'inside_score_ns', 'decision', 'i_ns', 'g_ns', 'spans_ns'}
S = {'seed_start', 'score_both', 'controls', 'cross', 'independent', 'joint_start', 'joint_checked', 'receipt_checked'}
for k, names, n in (('spans_ns', S, 18), ('inside_score_ns', {'fit', 'refit', 'tap'}, 18)):
    assert len(x[k]) == n and all(len(r) == 2 and r[0] in names and type(r[1]) is int and r[1] >= 0 for r in x[k])
    print(k, json.dumps(x[k]))
assert type(x['i_ns']) is int and type(x['g_ns']) is int
print('i_ns', x['i_ns'], 'g_ns', x['g_ns'], 'sum of spans', sum(r[1] for r in x['spans_ns']))
PY
date -Is
