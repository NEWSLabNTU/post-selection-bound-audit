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
dirs = sorted(glob.glob('cl13[0-2][0-9]_keyan10*')) + ['cl_handoff_keyan11', 'cl1329_keyan11']
files = []
for d in dirs:
    cand = []
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        if not os.path.isfile(p) or f.startswith('CLAIMS') or f.endswith('.nowfill'): continue
        if f.endswith('.md'): cand.append(p)
        elif f.startswith('OWNER') and f.endswith('.txt') and os.path.getsize(p) < 6000: cand.append(p)
    st = os.path.join(d, 'status')
    if os.path.isdir(st):
        for f in sorted(os.listdir(st)):
            if f.endswith('.md') and not f.startswith('CLAIMS'): cand.append(os.path.join(st, f))
    cand = latest(cand)
    cand.sort(key=lambda f: os.path.getmtime(f))
    files += cand
parts, cur, size = [], [], 0
LIM = 21000
for f in files:
    t = strip(open(f, encoding='utf-8', errors='replace').read())
    mt = time.strftime('%m-%d %H:%M', time.gmtime(os.path.getmtime(f) + 8*3600))
    block = '\n\n######## FILE: %s  (mtime 台北 %s, %d chars)\n%s\n' % (f, mt, len(t), t)
    if size + len(block) > LIM and cur:
        parts.append(cur); cur, size = [], 0
    cur.append(block); size += len(block)
if cur: parts.append(cur)
for i, p in enumerate(parts, 1):
    open(os.path.join(OUT, 'readD_%02d.txt' % i), 'w', encoding='utf-8').write(''.join(p))
    print('readD_%02d' % i, sum(len(b) for b in p), [re.search(r'FILE: (\S+)', b).group(1).split('/',0)[0][-44:] for b in p])
# large OWNER files: list with sizes
print('--- large OWNER files (not bundled):')
for d in dirs:
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        if f.startswith('OWNER') and f.endswith('.txt') and os.path.getsize(p) >= 6000:
            t = open(p, encoding='utf-8', errors='replace').read()
            print(p, len(t), 'chars; head:', t[:60].replace('\n', ' / '))
