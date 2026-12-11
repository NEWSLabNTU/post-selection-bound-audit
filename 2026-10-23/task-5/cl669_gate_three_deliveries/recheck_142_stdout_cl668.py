"""CL668 reviewer recheck of SSH receipt 0158 stdout: A1/A2 digests, GPU line, converter source lines.
Usage: python3 this.py <stdout.txt> <upstream list .sha256> <t1_imports.txt>"""
import json, sys, re, hashlib
out, lst, t1 = sys.argv[1:4]
print('STDOUT_SHA256', hashlib.sha256(open(out,'rb').read()).hexdigest())
rows = open(out, encoding='utf-8').read().split('\n')
up = {}
for l in open(lst, encoding='utf-8'):
    if l.strip():
        d, p = l.split(None, 1); up[p.strip().lstrip('*')] = d
obs = {}
for r in rows:
    if r.startswith('SHA '):
        j = json.loads(r[4:]); obs[j['path']] = j['sha256']
same = [p for p in up if obs.get(p) == up[p]]; diff = [p for p in up if obs.get(p) != up[p]]
print('A1 list=%d observed=%d same=%d different=%d missing=%d' % (len(up), len(obs), len(same), len(diff), sum(1 for p in up if p not in obs)))
for p in diff: print('A1 DIFFERENT', p, obs.get(p))
m = re.search(r'"file": "unitraj/datasets/base_dataset.py", "sha256": "([0-9a-f]{64})"', open(t1, encoding='utf-8').read())
print('A2 t1_imports=%s observed=%s equal=%s' % (m.group(1), obs.get('unitraj/datasets/base_dataset.py'), m.group(1) == obs.get('unitraj/datasets/base_dataset.py')))
for r in rows[:4]: print(r[:1500])
for r in rows:
    if r.startswith('SOURCE ') and 'converter/nuplan/utils.py' in r[:200]:
        src = json.loads(r[7:])['lines']
        print('UTILS_LINES', len(src))
        for a, b in ((150, 166), (196, 254), (286, 300), (524, 529)):
            for i in range(a, b + 1): print('%4d| %s' % (i, src[i - 1]))
            print('    ...')
        for i, s in enumerate(src, 1):
            if re.search(r'right_boundary|left_boundary|boundary', s): print('B%4d| %s' % (i, s.strip()[:150]))
