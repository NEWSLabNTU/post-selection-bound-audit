import hashlib, re, sys, pathlib
W = pathlib.Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
T5 = pathlib.Path('D:/Codex/2026-10-23/task-5')
text = (W/'draft_a.md').read_text(encoding='utf-8')
body, block = text.split('```claims\n')
block = block.split('```')[0]
ids = []
for ln in block.splitlines():
    p = [x.strip() for x in ln.split(' | ')]
    ids.append(p[0])
    if p[1] == 'nocode':
        continue
    f = T5/p[2][3:].replace('\\', '/')
    if not f.exists():
        print('MISSING FILE', ln); continue
    if p[1] in ('exec', 'sha'):
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        print('ok ' if h == p[3] else 'BAD', p[0], p[1], f.name)
    else:
        n = int(p[3]); want = re.match(r'contains "(.*)"$', ' | '.join(p[4:])).group(1)
        lines = f.read_text(encoding='utf-8', errors='replace').split('\n')
        got = lines[n-1]
        print('ok ' if want in got else 'BAD', p[0], f.name, n, repr(got[:170]))
used = set(re.findall(r'\[([CN]\d+)\]', body))
print('used not in block', sorted(used-set(ids)))
print('in block not used', sorted(set(ids)-used))
# files named in the text
F = T5/'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
for m in sorted(set(re.findall(r'`([^`]+)`', body))):
    if re.search(r'\.(py|md|diff|txt|json|tsv)$', m) and ' ' not in m:
        q = [F/m.replace('\\','/'), F/'projection_sign/frozen'/m, F/'projection_sign/womdr'/m, T5/'cl1329_keyan11/da29/r2/collect_01/fit29'/m.replace('fit29/',''), T5/'cl1335_mtr_womd_s7_registration'/m]
        q = [x for x in q if x.exists()]
        print('named', m, '->', [str(x.relative_to(T5)) for x in q] or 'NOT FOUND')
