from pathlib import Path
import hashlib,re,sys
d=Path(__file__).resolve().parent
root=d.parent
doc=(d/'DISPATCH_CODEX_W12_FINAL_REVIEW.md').read_text(encoding='utf-8-sig')
rows=re.findall(r'^(C\d+) \| (sha|line) \| T5\\([^|]+?) \| (.*)$',doc,re.M)
paths={}
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1]=='check':
    ok=True
    for k,kind,rel,spec in rows:
        p=root/rel
        if kind=='sha':
            value=digest(p)
            passed=value==spec
        else:
            n,part=spec.split(' | contains ')
            value=p.read_text(encoding='utf-8-sig').splitlines()[int(n)-1]
            passed=part.strip('"') in value
        print(k, 'PASS' if passed else 'FAIL',rel,value)
        ok &= passed
    p=root/'cl449_heldout_blind_fit_entry/code/cl449/truth.py'
    expected=(root/next(r for k,t,r,s in rows if k=='C15')).read_text().splitlines()[9].split()[0]
    print('truth.py',digest(p),digest(p)==expected)
    sys.exit(0 if ok and digest(p)==expected else 1)
for k,kind,rel,spec in rows: paths[k]=root/rel
paths['truth']=root/'cl449_heldout_blind_fit_entry/code/cl449/truth.py'
for k in sys.argv[2:]:
    print(k,paths[k].name)
    for i,line in enumerate(paths[k].read_text(encoding='utf-8-sig').splitlines(),1): print(f'{i}: {line}')
