"""Item 2a of the coordinator arrangement (ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md): compare, by digest, the files
named in DenseTNT's delegated acceptance (prompt field of DELEGATED_T1_K6_ACCEPTANCE.json) with the files of the same
name in the NDPNet reader package p01, which is also the S5 code (FILES.json 4ec1182a...).

DenseTNT has two copies of these names on the PC, both shown:
  K6  = the DenseTNT K6 a03 bundle that produced the accepted 107-group evidence (newnum/a03/r2/numeric_a03; its
        stage_a03.json must equal the digest the a03 launch log printed);
  T1  = DenseTNT's T1 code as copied from 241 (dense_t1_sum/join_supp/code241; every file checked against its FILES.json).
NDPNet: every p01 file with that base name, from the p01 FILES.json (digest-pinned), each checked on disk.
usage: compare_named_01.py <T5> <out file, new>.  Reads code only; writes the out file; prints the same lines.
"""
import hashlib, json, os, re, sys

T5, OUT = sys.argv[1], sys.argv[2]
K = os.path.join(T5, 'cl1329_keyan11')
ACC = os.path.join(T5, 'cl1330_keyan10', 't1', 'DELEGATED_T1_K6_ACCEPTANCE.json')
A03 = os.path.join(K, 'newnum', 'a03')
K6ROOT = os.path.join(A03, 'r2', 'numeric_a03')
T1ROOT = os.path.join(K, 'dense_t1_sum', 'join_supp', 'code241')
P01 = os.path.join(K, 'ndp_s5_port', 'nl04', 'code')
P01_FILES_SHA = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
out, ok = [], True


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(c, m):
    global ok
    if not c:
        ok = False
        out.append('CHECK FAIL ' + m)


def walk(root):
    found = {}
    for d, _, fs in os.walk(root):
        for f in fs:
            found.setdefault(f, []).append(os.path.join(d, f))
    return found


acc = json.loads(open(ACC, 'rb').read())
out.append('acceptance %s sha256 %s' % (os.path.relpath(ACC, T5), sha(open(ACC, 'rb').read())))
names = re.findall(r'([A-Za-z_][A-Za-z0-9_]*):\d+[–-]\d+', acc['prompt'])
names = list(dict.fromkeys(names))
out.append('named in prompt (%d): %s' % (len(names), ', '.join(names)))
need(len(names) == 8, 'expected 8 named files')
# K6 a03 bundle identity: the launch log printed stage_a03.json's digest
log = open(os.path.join(A03, 'LAUNCH_a03_01.log.txt'), 'rb').read().decode('utf-8')
st = re.findall(r'stage_a03\.json ([0-9a-f]{64})', log)
stage = sha(open(os.path.join(A03, 'r2', 'stage_a03.json'), 'rb').read())
out.append('K6 a03 bundle: stage_a03.json %s; launch log printed %s' % (stage, st))
need(st and all(x == stage for x in st), 'stage_a03.json differs from the launch log')
# T1 copy: FILES.json
t1files = json.loads(open(os.path.join(T1ROOT, 'FILES.json'), 'rb').read())
out.append('T1 copy FILES.json sha256 %s, %d entries' % (sha(open(os.path.join(T1ROOT, 'FILES.json'), 'rb').read()), len(t1files)))
p01b = open(os.path.join(P01, 'FILES.json'), 'rb').read()
need(sha(p01b) == P01_FILES_SHA, 'p01 FILES.json digest')
p01 = json.loads(p01b)
k6w, t1w = walk(K6ROOT), walk(T1ROOT)
rows, diffs = [], []
for n in names:
    py = n + '.py'
    k6 = [(os.path.relpath(p, K6ROOT).replace('\\', '/'), sha(open(p, 'rb').read())) for p in k6w.get(py, [])]
    t1 = []
    for p in t1w.get(py, []):
        rel = os.path.relpath(p, T1ROOT).replace('\\', '/')
        h = sha(open(p, 'rb').read())
        need(t1files.get(rel) == h, 'T1 copy %s not as in its FILES.json' % rel)
        t1.append((rel, h))
    nd = []
    for rel, h in p01.items():
        if rel.rsplit('/', 1)[-1] == py:
            need(sha(open(os.path.join(P01, rel), 'rb').read()) == h, 'p01 %s on disk' % rel)
            nd.append((rel, h))
    need(len(k6) <= 1 and len(t1) <= 1, '%s: more than one DenseTNT copy' % py)
    k6h, t1h = (k6[0][1] if k6 else None), (t1[0][1] if t1 else None)
    for rel, h in nd or [(None, None)]:
        vk = 'no NDPNet file' if h is None else ('no K6 file' if k6h is None else ('EQUAL' if h == k6h else 'DIFFERENT'))
        vt = 'no NDPNet file' if h is None else ('no T1 file' if t1h is None else ('EQUAL' if h == t1h else 'DIFFERENT'))
        rows.append((py, k6h, t1h, rel, h, vk, vt))
        if 'DIFFERENT' in (vk, vt):
            diffs.append(py)
    out.append('FILE %s | K6 %s %s | T1 %s %s | NDPNet %s' % (
        py, k6[0][0] if k6 else '-', k6h or '-', t1[0][0] if t1 else '-', t1h or '-',
        '; '.join('%s %s' % x for x in nd) or '-'))
out.append('TABLE name | DenseTNT K6 a03 | DenseTNT T1 | NDPNet p01 | NDPNet vs K6 | NDPNet vs T1')
for py, k6h, t1h, rel, h, vk, vt in rows:
    out.append('ROW %s | %s | %s | %s | %s | %s' % (py, (k6h or '-')[:12], (t1h or '-')[:12], (h or '-')[:12], vk, vt))
out.append('DIFFERENT %d: %s' % (len(set(diffs)), ', '.join(dict.fromkeys(diffs))))
out.append('RESULT %s' % ('DONE' if ok else 'CHECK FAILED'))
text = '\n'.join(out) + '\n'
with open(OUT, 'xb') as f:
    f.write(text.encode('utf-8'))
print(text, end='')
sys.exit(0 if ok else 1)
