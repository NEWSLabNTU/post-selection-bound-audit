import hashlib,json,os,sys
from pathlib import Path
ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
sys.path.insert(0,str(ROOT/'amendment04'))
import cl286_truth as t
cfg=json.loads((ROOT/'amendment04/config.json').read_bytes())
cfg['paths']['data']=str(ROOT/'probe_data');Path(cfg['paths']['data']).mkdir()
work=ROOT/'preflight_runs/probe/h_attempts/probe/rehearsal';work.mkdir(parents=True)
(work/'SYNTHETIC_NOT_RESULTS.txt').write_text('synthetic bookkeeping only; no run_role called\n')
auth=('probe','1'*64,'probe','2'*64)
first=t.persist_role_result(work,'A1',None,cfg,auth,synthetic_root=work)
ref=json.loads((work/'A1.result.json').read_bytes())
assert Path(ref['path']).is_relative_to(work)
default=ROOT/'probe_real_default';default.mkdir()
second=t.persist_role_result(default,'A1',None,cfg,auth)
ref2=json.loads((default/'A1.result.json').read_bytes())
token=hashlib.sha256(t.document_bytes(dict(directory=str(default.resolve()),freeze=auth[1],binding=auth[3]))).hexdigest()
assert Path(ref2['path'])==Path(cfg['paths']['data'])/'continuation'/token/'A1.result.json'
assert first==second
rejected=0
for invalid in (ROOT,ROOT/'probe_data',work.parent):
    try:t.persist_role_result(work,'A2',None,cfg,auth,synthetic_root=invalid)
    except ValueError:rejected+=1
assert rejected==3
print(json.dumps(dict(synthetic_reference=ref,real_default_reference=ref2,invalid_roots_rejected=rejected,pid=os.getpid(),session=os.getsid(0),nice=os.getpriority(os.PRIO_PROCESS,0))))
