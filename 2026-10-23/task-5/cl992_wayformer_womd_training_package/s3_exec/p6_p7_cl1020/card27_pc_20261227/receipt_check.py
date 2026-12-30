"""Validate one already saved PC receipt without any host access."""
from pathlib import Path
from datetime import datetime
import hashlib,sys,json,csv,ast
D=Path(__file__).resolve().parent
T=D.parents[3]
H=lambda b:hashlib.sha256(b).hexdigest()
def eq(key,a,b):
    print(key,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit('HOLD '+key)
def main():
    eq('self',H(Path(__file__).read_bytes()),sys.argv[1])
    n=int(sys.argv[2])
    p=T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%04d_10.4.42.241'%n)
    s=(D/'card27_241_r2.sh').read_bytes()
    eq('source',H(s),'189f162e1462cb187d67bd4e15552c9daf4b4a8a03b7f002d2916654a181f4f5')
    eq('wrapper',H((p.parent.parent/'ssh_log.py').read_bytes()),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    outer=json.loads((D/'records/outer.json').read_text(encoding='utf8'))
    eq('outer',outer['exit_code'],0)
    eq('returned ID',('[ssh_log] #%d host=10.4.42.241 rc=0'%n) in outer['output'],True)
    files={k:(p/k).read_bytes() for k in ['stdout.txt','stderr.txt','request.txt','meta.json']}
    for k,a in files.items():print(p/k,H(a),len(a))
    m=json.loads(files['meta.json'])
    eq('n/host/remote',(m['n'],m['host'],m['rc']),(n,'10.4.42.241',0))
    print('time',m['start'],m['end'])
    eq('chronology',datetime.fromisoformat(m['start'])<=datetime.fromisoformat(m['end']),True)
    eq('LF match',files['request.txt'].replace(b'\r\n',b'\n')==s,True)
    for k,b in [('request',s),('stdout',files['stdout.txt']),('stderr',files['stderr.txt'])]:
        eq(k,H(b),m[k+'_sha256'])
    eq('stderr',files['stderr.txt'],b'')
    r=files['stdout.txt'].decode('utf8').splitlines()
    eq('terminator',r[-1],'CARD27 END')
    eq('lines',len(r),41)
    for i in (0,1):
        a=next(csv.reader([r[i]],skipinitialspace=True))
        eq('device '+str(i),len(a)==4 and a[0]==str(i) and bool(a[1]) and int(a[2])>=0 and 0<=int(a[3])<=100,True)
        print('observed',r[i])
    for i,k in enumerate(['evo','home'],2):
        a=r[i].split()
        eq('volume '+k,len(a)==4 and a[:2]==['VOL',k] and min(int(a[2]),int(a[3]))>=0,True)
        print('observed',r[i])
    names=('zero_gates','N1_a0','N1b_a0','N2_a0','N2_a1','N1_a1','N1b_a1','N1_a2','N1b_a2','N1_a3','N1b_a3')
    rows=iter(r[4:-1])
    counts={}
    def verify(kind,expected,absent):
        a=next(rows).split()
        eq('location',a[:-1],expected)
        eq('state '+a[-1],a[-1] in ('PRESENT','MISSING_PARENT',absent),True)
        z=counts.setdefault(kind,{})
        z[a[-1]]=z.get(a[-1],0)+1
    for seed,z in [(20261006,1),(20261007,0),(20261008,0)]:
        for i,name in enumerate(names):
            key={'zero_gates':'zero marker','N2_a0':'N2 1cm marker','N2_a1':'N2 10cm marker'}.get(name,'N1 and N1b markers')
            verify(key,['WF',str(seed),str(z+i),name],'MISSING_MARKER')
            if i==0:verify('zero rows',['ZERO_ROWS',str(seed),str(z)],'MISSING_FILE')
    eq('end',list(rows),[])
    print('counts',counts)
    for k,b in files.items():eq('unchanged '+k,H((p/k).read_bytes()),H(b))
    eq('self end',H(Path(__file__).read_bytes()),sys.argv[1])
    print('RESULT: PASS')
with (D/'records/receipt_check.txt').open('x',encoding='utf8') as out:
    sys.stdout=out
    main()
