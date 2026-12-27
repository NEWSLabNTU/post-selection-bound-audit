"""Title 5, own count, and which manifest covers what. A: text-like non-empty files in the listed entries, and how many have a row of their own (path on C:) in MANIFEST.tsv of from_c_1224 (first) and of from_c_1224_b (second).
B: the examples: digest on C:, files on D: with the same digest, and how many different contents named drive.py stand in the first copy. C: 400 rows of text_index.tsv taken at even steps: do both sides have that digest?
D: do the results of the reviews name a script without its folder? Reads only."""
import json, os, re, sys, stat
from collections import defaultdict, Counter
from hashlib import sha256
R = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt'
S = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
L = lambda p: p if p.startswith('\\\\?\\') else '\\\\?\\' + p
TEXT = {'.py', '.sh', '.md', '.txt', '.diff', '.patch', '.tsv', '.csv', '.cmd', '.bat', '.ps1', '.js', '.log', '.yaml', '.yml', '.toml', '.command', '.html'}
dig = lambda p: sha256(open(L(p), 'rb').read()).hexdigest()
def man(d):
    r = {}
    for x in open(R + '\\' + d + '\\MANIFEST.tsv', encoding='utf-8').read().split('\n')[1:]:
        if x: h, b, n, p, c, e = x.split('\t'); r[c.replace('/', '\\')] = (h, p)
    return r
A, B = man('from_c_1224'), man('from_c_1224_b')
ent = [m[1] for m in re.finditer(r"\(r'(.+)', \d+, \d+, \d+, \d+\),", open(UP + '\\real_list.txt', encoding='utf-8').read())]
print('entries', len(ent), 'nested', sum(any(a != b and a.startswith(b + '\\') for b in ent) for a in ent))
n = Counter(); T = []
todo = [L(e) for e in ent]
while todo:
    x = todo.pop()
    if os.path.isfile(x): continue
    for e in os.scandir(x):
        s = e.stat(follow_symlinks=False)
        if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT: n['link'] += 1; continue
        if e.is_dir(follow_symlinks=False): todo.append(e.path); continue
        if s.st_size and os.path.splitext(e.name)[1].lower() in TEXT:
            p = e.path[4:]; T.append(p); n['text'] += 1; n['row in first'] += p in A; n['row in first or second'] += p in A or p in B
print(dict(n))
print('--- B')
for q in ('w/review41h/drive.py', 'w/review41h/lib.py', 'w/review41h/hooks24.py', 'w/review41h/hooks41e.py', 'w/review26/c_break/pkg/code/seed41.py'):
    p = S + '\\' + q.replace('/', '\\')
    if not os.path.exists(L(p)): print(q, 'NOT THERE'); continue
    h = dig(p); print(q, h[:12], 'own row', p in A, p in B, 'rows with this digest', [v[1] for v in A.values() if v[0] == h][:2])
c = defaultdict(list)
for k, (h, p) in A.items():
    if p.endswith('/drive.py'): c[h].append(p)
print('different drive.py in the first copy', len(c), [v[0] for v in c.values()])
print('--- C')
rows = [x.split('\t') for x in open(UP + '\\lost_for_good\\text_index.tsv', encoding='utf-8').read().split('\n')[1:] if x]
bad = 0; k = rows[::max(1, len(rows) // 400)]
for h, b, q, d, own in k:
    try: ok = dig(S + '\\' + q.replace('/', '\\')) == h == dig(R + '\\' + d.replace('/', '\\'))
    except OSError as e: ok = False; print(type(e).__name__, q, d)
    bad += not ok
print('index rows', len(rows), 'looked at', len(k), 'wrong', bad, 'own row', sum(r[4] == 'yes' for r in rows))
print('files on D: named by the index that lie in scratch_122x', sum(r[3].startswith('scratch_122') for r in rows))
print('--- D')
for w in ('wf_74d18f85-26c', 'wf_8b830df0-82f', 'wf_f773d08d-f0e'):
    t = open(R + '\\from_c_1224\\session\\workflows\\' + w + '.json', encoding='utf-8').read()
    for m in list(re.finditer(r'.{90}(?<![A-Za-z0-9_])(?:drive|lib|hooks24|hooks41e)\.py.{60}', t))[:4]: print(w, m[0])
