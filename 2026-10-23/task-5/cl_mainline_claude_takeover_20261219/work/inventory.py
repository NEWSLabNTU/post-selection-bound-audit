import os, re, sys, glob, hashlib
T5 = os.path.expanduser('~/mnt/task-5')
os.chdir(T5)
def strip(txt):
    # drop ```claims ...``` and ```access ...``` blocks
    out, skip = [], False
    for ln in txt.splitlines():
        if ln.startswith('```claims') or ln.startswith('```access'):
            skip = True; continue
        if skip:
            if ln.startswith('```'): skip = False
            continue
        out.append(ln)
    return '\n'.join(out)
def latest(files):
    # group by stem without _rN, keep highest revision
    groups = {}
    for f in files:
        b = os.path.basename(f)
        m = re.match(r'^(.*?)(?:_r(\d+))?(\.[A-Za-z0-9]+)$', b)
        stem, rev, ext = m.group(1), int(m.group(2) or 1), m.group(3)
        key = (os.path.dirname(f), stem, ext)
        if key not in groups or rev > groups[key][0]:
            groups[key] = (rev, f)
    return sorted(v[1] for v in groups.values())
cats = {}
ml = sorted(glob.glob('cl_mainline_*'))
rev, nxt, fab = [], [], []
for d in ml:
    if 'claude_takeover' in d: continue
    for root, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(root, f)
            if f.startswith('CLAIMS') or not f.endswith('.md'): continue
            if f.startswith('REVIEW') and 'FABLE' not in f.upper() and 'consult' not in root: rev.append(p)
            elif f.startswith(('NEXT', 'SUPP', 'SUPPLEMENT', 'WAYFORMER', 'MAINLINE_BOARD')): nxt.append(p)
            else: fab.append(p)
cats['A_review'] = latest(rev); cats['B_next'] = latest(nxt); cats['C_other_md'] = latest(fab)
k = []
for d in sorted(glob.glob('cl13[0-2][0-9]_keyan10*')) + ['cl1329_keyan10', 'cl1329_keyan11', 'cl_handoff_keyan11']:
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        if os.path.isfile(p) and f.endswith('.md') and not f.startswith('CLAIMS'):
            k.append(p)
    st = os.path.join(d, 'status')
    if os.path.isdir(st):
        for f in sorted(os.listdir(st)):
            if f.endswith('.md') and not f.startswith('CLAIMS'): k.append(os.path.join(st, f))
cats['D_keyan'] = latest(k)
tot = 0
for c, fl in cats.items():
    s = 0
    print('==', c, len(fl))
    for f in fl:
        t = strip(open(f, encoding='utf-8', errors='replace').read())
        s += len(t)
        print('  %7d  %s' % (len(t), f))
    print('  chars', s); tot += s
print('TOTAL chars', tot)
