import sys,re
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
for p in sys.argv[1:]:
    a=None
    if '@' in p:
        p,rng=p.split('@'); a=[int(x) for x in rng.split(':')]
    t=strip(open(p,encoding='utf-8',errors='replace').read())
    t=re.sub(r'(\[C\d+\])+','',t)
    if a: t=t[a[0]:a[1]]
    print('\n######## FILE: %s (%d chars shown)\n%s'%(p,len(t),t))
