"""Appendix to item 2a: every file that DenseTNT's T1 code (dense_t1_sum/join_supp/code241, FILES.json) and the NDPNet
p01 package (FILES.json 4ec1182a..., reader package = S5 code) hold at the same relative path (p01 keeps the reader tree
under 'tree/'; code241 keeps it at its root).  Digests from both FILES.json, each file re-hashed on disk.
usage: compare_shared_01.py <T5> <out file, new>
"""
import hashlib, json, os, sys

T5, OUT = sys.argv[1], sys.argv[2]
K = os.path.join(T5, 'cl1329_keyan11')
T1ROOT = os.path.join(K, 'dense_t1_sum', 'join_supp', 'code241')
P01 = os.path.join(K, 'ndp_s5_port', 'nl04', 'code')
P01_FILES_SHA = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'


def sha(b):
    return hashlib.sha256(b).hexdigest()


out, ok = [], True
tb = open(os.path.join(T1ROOT, 'FILES.json'), 'rb').read()
pb = open(os.path.join(P01, 'FILES.json'), 'rb').read()
ok = sha(pb) == P01_FILES_SHA
t1, p01 = json.loads(tb), json.loads(pb)
out.append('DenseTNT T1 FILES.json %s (%d) | NDPNet p01 FILES.json %s (%d, pinned %s)' % (
    sha(tb), len(t1), sha(pb), len(p01), 'OK' if ok else 'MISMATCH'))
pairs = []
for rel, h in sorted(p01.items()):
    other = rel[5:] if rel.startswith('tree/') else rel
    if other in t1:
        hp = sha(open(os.path.join(P01, rel), 'rb').read())
        ht = sha(open(os.path.join(T1ROOT, other), 'rb').read())
        if hp != h or ht != t1[other]:
            ok = False
            out.append('ON-DISK MISMATCH %s' % rel)
        pairs.append((other, h, t1[other]))
eq = [p for p in pairs if p[1] == p[2]]
df = [p for p in pairs if p[1] != p[2]]
out.append('SHARED paths %d | equal %d | different %d' % (len(pairs), len(eq), len(df)))
for other, hn, hd in df:
    out.append('DIFF %s | NDPNet %s | DenseTNT T1 %s' % (other, hn[:12], hd[:12]))
for other, hn, hd in eq:
    out.append('SAME %s | %s' % (other, hn[:12]))
out.append('RESULT %s' % ('DONE' if ok else 'CHECK FAILED'))
text = '\n'.join(out) + '\n'
with open(OUT, 'xb') as f:
    f.write(text.encode('utf-8'))
print(text, end='')
sys.exit(0 if ok else 1)
