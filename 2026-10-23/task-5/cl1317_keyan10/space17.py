"""CL1317. Reconcile an existing 118 C05 record on the PC. No job control."""
from pathlib import Path
import hashlib,re,json,sys
d=Path(__file__).resolve().parents[1]/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
for name,digest in zip(sys.argv[1::2],sys.argv[2::2]):
    assert re.fullmatch('cl1317_[a-z0-9_]+',name)
    raw=(d/'n0_entry/records'/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    s=raw.decode()
    assert 'EXIT 0' in s.splitlines()[-1] and 'newslab-118-server' in s
    print(name,s.splitlines()[-1])
    volumes=json.loads(next(l for l in s.splitlines() if l.startswith('[{')))
    assert len(volumes)==2
    rows=re.findall(r'^202610(0[678])\.([01])/windows w=(\d+) a=(\d+) disk0=(\d+) disk1=(\d+) other=(\d+)',s,re.M)
    assert rows and len({x[:2] for x in rows})==len(rows)
    for seed in ['06','07','08']:
        parts=[tuple(map(int,x[2:])) for x in rows if x[0]==seed]
        if not parts: continue
        w,n,x,y,bad=map(sum,zip(*parts))
        assert not bad and 0<w<=5858 and 0<n<=3299254 and 0<=x+y-5845*n<=4095*w
        print(seed,w,n,x,y)
    for i,(dev,share,floor) in enumerate([('/dev/nvme0n1p2',8948588544,30000000000),('/dev/nvme1n1p1',10347745280,15000000000)]):
        v=volumes[i]
        assert v['device']==dev and v['site_criterion'] and v['block']==4096
        f=min(v['available'],int(re.search(r'^'+dev+r'\s+(\d+)',s,re.M)[1]))
        credit=sum(int(x[4+i]) for x in rows)
        assert credit%4096==0
        delta=f+credit-3*share-floor
        print('D',i,'free',f,'credited',credit,'entry_delta',delta,'full_delta',delta-512000000,'inodes',v['free_inodes'])
    print('\n'.join(l for l in s.splitlines() if l.startswith(('STOP ','YIELD ','complete ')) or 'actual end exit 1' in l or '/exit rc' in l))
