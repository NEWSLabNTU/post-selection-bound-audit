"""DRAFT, not run by CL540: save versions immediately before authorized launch."""
from pathlib import Path
import argparse,datetime,hashlib,json,subprocess
P=argparse.ArgumentParser();P.add_argument('--record-id',required=True);P.add_argument('--config-sha',required=True);P.add_argument('--query-sha',required=True);a=P.parse_args()
C=Path(__file__).resolve().parent;B=C.parent;cfgpath=B/'amendment04/config.json';query=C/'p8_startup_versions_query.py'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(cfgpath)==a.config_sha and sha(query)==a.query_sha
assert a.record_id and all(c.isalnum() or c in '_-' for c in a.record_id)
dest=B/'startup_records'/a.record_id;dest.mkdir(parents=True,exist_ok=False)
cfg=json.loads(cfgpath.read_bytes());before={str(p):sha(p) for p in (Path(__file__),query,cfgpath)}
def save(n,v):
    with (dest/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
save('before.json',dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),files=before))
ssh=[cfg['desktop']['ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',cfg['desktop']['target']]
rc=1
try:
    for name,command,data in [('nvidia','nvidia-smi',None),('versions',cfg['launch']['python']+' -B -',query.read_bytes())]:
        save(name+'.command.json',dict(argv=ssh+[command]))
        with (dest/(name+'.stdout.txt')).open('xb') as out,(dest/(name+'.stderr.txt')).open('xb') as err:done=subprocess.run(ssh+[command],input=data,stdout=out,stderr=err,timeout=90)
        save(name+'.exit.json',dict(rc=done.returncode));assert done.returncode==0
    versions=json.loads((dest/'versions.stdout.txt').read_bytes());assert versions['executable']==cfg['launch']['python']
    assert all(versions[k] for k in ('python','numpy','h5py'));save('STARTUP_VERSIONS.json',versions);rc=0
finally:
    after={p:sha(Path(p)) for p in before};save('after.json',dict(rc=rc,files=after,unchanged=before==after));assert before==after
