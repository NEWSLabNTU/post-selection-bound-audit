import os, re, glob, time
T5 = os.path.expanduser('~/mnt/task-5'); os.chdir(T5)
OUT = 'cl_mainline_claude_takeover_20261219/work'
def strip(txt):
    out, skip = [], False
    for ln in txt.splitlines():
        if ln.startswith('```claims') or ln.startswith('```access'):
            skip = True; continue
        if skip:
            if ln.startswith('```'): skip = False
            continue
        out.append(ln.rstrip())
    return '\n'.join(out).strip()
def latest(files):
    g = {}
    for f in files:
        b = os.path.basename(f)
        m = re.match(r'^(.*?)(?:_r(\d+))?(\.[A-Za-z0-9]+)$', b)
        key = (os.path.dirname(f), m.group(1), m.group(3)); rev = int(m.group(2) or 1)
        if key not in g or rev > g[key][0]: g[key] = (rev, f)
    return [v[1] for v in g.values()]
SKIP = {'cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md',
        'cl_mainline_supp_243_20261219/SUPP_KEYAN11_243_NDPNET_MTR_20261219_r2.md'}
files = []
for d in sorted(glob.glob('cl_mainline_*')):
    if 'claude_takeover' in d or 'board' in d: continue
    for root, _, fs in os.walk(d):
        for f in fs:
            if f.endswith('.md') and not f.startswith('CLAIMS'):
                files.append(os.path.join(root, f))
files = [f for f in latest(files) if f not in SKIP]
# drop duplicate consult copy (consult/QUESTION vs consult/full/QUESTION identical size) keep 'full'
files = [f for f in files if not (f.endswith('cl_mainline_next_keyan11_active_20261218/consult/QUESTION_MODELS.md') or 'consult/SCOPE_REVIEW_r3' in f)]
files.sort(key=lambda f: os.path.getmtime(f))
parts, cur, size = [], [], 0
LIM = 20000
for f in files:
    t = strip(open(f, encoding='utf-8', errors='replace').read())
    mt = time.strftime('%m-%d %H:%M', time.gmtime(os.path.getmtime(f) + 8*3600))
    block = '\n\n######## FILE: %s  (mtime 台北 %s, %d chars)\n%s\n' % (f, mt, len(t), t)
    if size + len(block) > LIM and cur:
        parts.append(cur); cur, size = [], 0
    cur.append(block); size += len(block)
if cur: parts.append(cur)
for i, p in enumerate(parts, 1):
    open(os.path.join(OUT, 'readM_%02d.txt' % i), 'w', encoding='utf-8').write(''.join(p))
    print('readM_%02d' % i, sum(len(b) for b in p), [re.search(r'FILE: (\S+)', b).group(1).split('/')[-1] for b in p])
