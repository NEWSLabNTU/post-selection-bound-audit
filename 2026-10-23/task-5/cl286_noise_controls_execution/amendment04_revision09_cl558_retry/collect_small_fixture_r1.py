"""Retain post-run read-only output before asserting P2/P3 completion identities."""
from pathlib import Path
import argparse,hashlib,json,shlex,subprocess,time
P=argparse.ArgumentParser();P.add_argument('case',choices=['p2','p2_r1','p3']);a=P.parse_args()
C=Path(__file__).resolve().parent;R=C/'records';prefix=a.case+'_collect'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
info=json.loads((R/(a.case+'_build_metadata.json')).read_bytes());q=C/'collect_small_fixture_remote_r1.py';scripts={str(p):sha(p) for p in (Path(__file__),q)};save(prefix+'.before.json',dict(at=time.time(),scripts=scripts))
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241'];py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python';rc=1
try:
    for name,cmd,data in [(prefix+'_nvidia','nvidia-smi',None),(prefix+'_raw',shlex.join([py,'-B','-',info['root']]),q.read_bytes())]:
        save(name+'.argv.json',dict(argv=ssh+[cmd]))
        with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:done=subprocess.run(ssh+[cmd],input=data,stdout=out,stderr=err,timeout=90)
        save(name+'.exit.json',dict(at=time.time(),rc=done.returncode));assert done.returncode==0
    data=json.loads((R/(prefix+'_raw.stdout.txt')).read_bytes());want={n:info['package_source_sha256'][n] for n in data['core_sha256']}
    assert data['core_sha256']==data['source_sha256']==want
    assert not data['forbidden']
    assert data['events']==dict(opens=15,closes=15,identities=1)
    assert [r['role'] for r in data['spawns']]==['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]
    assert len(data['crosses'])==6 and data['terminal']['value']['status']=='completed' and len(data['roles'])==15
    if a.case=='p3':
        v=data['original89']['value'];assert v['passed'] and len(v['assertions'])==89 and all(r['ok'] for r in v['assertions'])
    save(prefix+'.PASSED.json',dict(passed=True,source_byte_equal=True,actual_synthetic_opens=15,forbidden_calls=0,spawns=15,crosses=6,original89_assertions=89 if a.case=='p3' else None));rc=0
finally:
    after={p:sha(Path(p)) for p in scripts};save(prefix+'.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=scripts==after));assert scripts==after
