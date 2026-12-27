import ast, json, sys, time
from pathlib import Path
W = Path(sys.argv[1]); d = json.loads((W / sys.argv[2]).read_text('utf-8')); per, now = d['per'], d['now']
B = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad' + '\\'
real = {e[0][len(B):]: list(e[1:]) for e in (ast.literal_eval(x.strip().rstrip(',')) for x in (W.parent / 'real_list.txt').read_text('utf-8').splitlines() if x.strip())}
f = lambda t: time.strftime('%m-%d %H:%M:%S', time.localtime(t))
print('looked at', f(now))
diff = [(k, v, per.get(k, [None])[:4]) for k, v in real.items() if per.get(k, [None])[:4] != v]
print('listed', len(real), 'other than the list', len(diff)); [print('  ', *x, 'newest', f(per[x[0]][4]) if x[0] in per else '-') for x in diff]
rest = {k: v for k, v in per.items() if k not in real}
print('not listed keys', len(rest), 'files', sum(v[0] for v in rest.values()))
for k, v in sorted(rest.items(), key=lambda x: -max(x[1][4], x[1][5]))[:15]: print('   rest', f(v[4]), f(v[5]), k, v[:4])
for k, v in sorted(((k, per[k]) for k in real if k in per), key=lambda x: -max(x[1][4], x[1][5]))[:8]: print('   listed', f(v[4]), f(v[5]), k)
