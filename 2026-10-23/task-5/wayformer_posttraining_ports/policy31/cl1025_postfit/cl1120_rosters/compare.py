import hashlib,re,sys
from pathlib import Path
here=Path(__file__).resolve().parent
other=here.parents[3]/'cl999_heldout_protected_build_prep/exec_build/cl1120_export'
def delta(a,b):
    return sorted(set(a)-set(b)),sorted(set(b)-set(a))
def eligible(e1,e2):
    return e1 is True and e2 is True
def read(p,sha,dev):
    b=p.read_bytes()
    obs=hashlib.sha256(b).hexdigest()
    print(p.name,'expected digest',sha,'observed',obs)
    if sha!=obs: raise ValueError('digest')
    rows=b.decode('ascii').splitlines()
    if not rows or rows!=sorted(rows) or b!=''.join(x+'\n' for x in rows).encode(): raise ValueError('format')
    if any(not re.fullmatch(r'[A-Za-z0-9_.-]+'+(r'\|[0-9]+\|ego' if dev else ''),x) for x in rows): raise ValueError('key')
    print(p.name,'rows',len(rows),'duplicates expected 0 observed',len(rows)-len(set(rows)))
    return rows
def compare(a,b,dev):
    d=delta(a,b)
    print('expected 0 0 observed WF-only AB-only',len(d[0]),len(d[1]))
    for side,items in zip(('WF','AB'),d):
        for k in items: print(side+'-only',k)
    return not any(d) and len(a)==len(b)==len(set(a)) and (not dev or len(a)==2915)
def controls():
    a=['rec01','rec02']
    b=['rec01|1|ego','rec01|2|ego']
    for k,got,exp in [('E1 exact',delta(a,a),([],[])),('E1 replace',delta(a,['rec01','rec03']),(['rec02'],['rec03'])),('E2 exact',delta(b,b),([],[])),('E2 remove',delta(b,b[:1]),([b[1]],[])),('E3 both',eligible(True,True),True),('E3 false',eligible(False,True),False),('E3 missing',eligible(None,True),False)]:
        print(k,'expected',exp,'observed',got)
        if got!=exp: raise ValueError(k)
if __name__=='__main__':
    controls()
    if len(sys.argv)==1: sys.exit()
    kind=sys.argv[1]
    if kind=='dev':
        ok=compare(read(here/'wf_dev.txt',sys.argv[2],True),read(other/'dev_window_keys.txt',sys.argv[3],True),True)
        print('E-2',ok)
    elif kind=='train':
        m=read(other/'m0_recordings.txt',sys.argv[2],False)
        statuses=[compare(read(here/('wf_'+s+'.txt'),h,False),m,False) for s,h in zip(('06','07','08'),sys.argv[3:])]
        if len(statuses)!=3: raise ValueError('three seeds required')
        print('E-1',all(statuses))
    else: raise ValueError(kind)
