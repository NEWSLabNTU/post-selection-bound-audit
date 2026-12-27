"""Offline review of the existing 241 deployment records only."""
import csv, json, hashlib, re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
p7 = root / 'cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020'
send = p7 / 'records/cl1247/send'
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p):
    return p.read_text(encoding='utf-8-sig').splitlines()
def table(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f,delimiter='\t'))
    assert len(rows)==95 and len({r['241 target'] for r in rows})==95
    return {r['241 target']:r for r in rows}
index=send/'INDEX.txt'
assert digest(index)=='a6477b63e5dbe313b13380a3121b9bf5c5be8276e5b0db1bc1f4660f73327fca'
src=lines(index)
assert len(src)%2==0
for n in range(0,len(src),2):
    f=Path(src[n])
    assert f.parent.resolve()==send.resolve() and digest(f)==src[n+1], f.name
print('Index entries matched',len(src)//2)
pins=send.parent/'live_pinned.tsv'
assert digest(pins)=='d8220427c1842f988a988baf65b1ac2a6b8732832d4a965ca6e27cfeab6aa008'
approved=table(pins)
stages=['preflight','main_first_1_pause','main_first_2_start','main_first_3_resume','noise_from_ledger','rearm_chain']
def expectation(r,n):
    if r['result']=='MATCH':
        assert r['observed']==r['SHA256']
        return r['SHA256']
    if r['result']=='NEEDS_CREATION':
        assert r['241 target']=='/home/thsxw/wf_p7_cl1020/sets'
        return 'ABSENT' if n < -1 else '0700'
    assert r['result']=='STAGED_PC' and r['observed']=='ABSENT'
    path=r['241 target']
    at=0 if path.endswith('/preflight_s08.json') else next(i for i,step in enumerate(stages[1:],1) if '/s08_'+step+'_package/' in path)
    return r['SHA256'] if at<=n else 'ABSENT'
for n,name in [(-2,'initial')]+[(i-d,k+str(i)) for i in range(6) for d,k in [(1,'before'),(0,'after')]]:
    t=table(send/(name+'.tsv'))
    assert t.keys()==approved.keys()
    for path,r in approved.items():
        a=t[path]
        assert a['host']=='241' and a['current']==expectation(r,n)==a['stage_expected'] and a['stage_match']=='True',(name,path)
    print(name,len(t),'ok')
for n in range(6):
    log=lines(send/('send%d.txt'%n))
    assert any(re.fullmatch(r'\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0',s) for s in log)
    if n==0:
        assert log.count('PREFLIGHT_RC 0')==1
        rec,=[json.loads(s.split(' ',1)[1]) for s in log if s.startswith('PREFLIGHT_PASS ')]
        assert rec['windows']==8 and rec['epoch']==150 and rec['finite'] and rec['repeat_identical']
        assert rec['checkpoint_sha256']=='92814961b533ec65df92cd84da8fca6e0bba7d0e30f8555998249aa5ab9d84f1'
    else:
        assert sum(s.endswith(': OK') for s in log)>=1
    print(stages[n], 'rc 0')
a=lines(send/'after5.txt')
release=p7/'release_cl1204/final/main/RELEASE_P7_S08.json'
launch,=[json.loads(s) for s in a if s.startswith('{') and '"kind": "launch"' in s]
assert launch['release_sha256']==digest(release)
assert launch['seen']['ours']==[] and launch['seen']['free_mib']>=22928
assert sum(s.startswith('SESSION wfp7_s08_') for s in a)==6
print('Reference launch',launch['time'],launch['release_sha256'])
print('PASS 68 prior files, 26 new files, 1 directory, 6 server sessions')
