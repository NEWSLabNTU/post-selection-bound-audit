"""Before/after comparison of the own processes on 118 and 133 (survey records _01 and _02). Usage: <python> -B compare_state.py <out (new)>"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[1] / 'n0_entry/records'
out = []
for h in ('118', '133'):
    s = []
    for k in ('01', '02'):
        t = (R / ('survey%s_20261213_%s.txt' % (h, k))).read_text(encoding='utf-8', errors='replace')
        now = re.search(r'^NOW (\S+)', t, re.M).group(1)
        p = {(m.group(1), m.group(3)): (m.group(2), m.group(4)) for m in
             re.finditer(r'^PROC (\d+) ppid \d+ anchor (\S+) start (.*?) \| (.*)$', t, re.M)}
        s.append((now, p, sorted(re.findall(r'^(\S+): \d+ windows', t, re.M))))
    (n1, a, t1), (n2, b, t2) = s
    short = lambda c: re.sub(r'\s+', ' ', c)[:120]
    out.append('HOST %s before %s after %s' % (h, n1, n2))
    out.append('  tmux before %s' % t1); out.append('  tmux after  %s' % t2)
    for label, p in (('before', a), ('after', b)):
        ss = [(k[0], c) for k, (an, c) in p.items() if an == 'SSHD']
        long_ss = [x for x in ss if not re.search(r'^(sshd: |sh -c (env .*)?bash --noprofile|bash --noprofile)', x[1])]
        out.append('  held by SSH %s: %d (the survey call itself), other than the survey: %d %s' % (label, len(ss), len(long_ss), long_ss))
    out.append('  same pid and start time in both: %d' % len(set(a) & set(b)))
    out += ['  gone  %s %s %s' % (k[0], a[k][0], short(a[k][1])) for k in sorted(set(a) - set(b)) if a[k][0] != 'SSHD']
    out += ['  new   %s %s %s' % (k[0], b[k][0], short(b[k][1])) for k in sorted(set(b) - set(a)) if b[k][0] != 'SSHD']
Path(H / sys.argv[1]).open('x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('\n'.join(out))
