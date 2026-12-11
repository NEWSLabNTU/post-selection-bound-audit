"""Final local-only identity and retained-evidence inventory. No test execution."""
from pathlib import Path
import datetime,hashlib,json
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';W=B.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
before=sha(Path(__file__));rows=[]
for line in (B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt').read_text(encoding='utf-8').splitlines():
    digest,path=line.split(None,1);p=Path(path.strip())
    if 'amendment04_revision09_candidate_r1' in p.parts:
        rows.append(dict(path=str(p),expected=digest,actual=sha(p)))
prep=load(R/'CL558_PREPARATION.json');old=[]
for entry in prep['changes']:
    p=Path(entry['source']);old.append(dict(path=str(p),expected=entry['source_sha256'],actual=sha(p)))
retained=[]
targets={'p2_native.stderr.txt','p2_retry_check.supervisor.stderr.txt'}
for line in (B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE2.txt').read_text(encoding='utf-8').splitlines():
    digest,path=line.split(None,1);p=Path(path.strip())
    if p.name in targets:
        retained.append(dict(path=str(p),expected=digest,actual=sha(p)))
design=B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md'
formal=W/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
snapshot=load(R/'p2_r1_native.before.json')
events=[json.loads(l) for l in (R/'pipeline.events.jsonl').read_text().splitlines()]
status={}
for name in ['pipeline.after.json','pipeline.PASSED.json','pipeline.STOP.json','P2_R1_RESULT.json','p2_r1_collect.PASSED.json','P3_RESULT.json','p3_collect.PASSED.json','p3_native.after.json','p5.after.json','p6.after.json','p7.after.json']:
    p=R/name;status[name]=dict(exists=p.exists(),sha256=sha(p) if p.exists() else None,value=load(p) if p.exists() else None)
facts=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),script_before_sha256=before,candidate_files=rows,old_source_files=old,retained_first_failures=retained,formal_log=dict(path=str(formal),before=snapshot['formal_sha256'],after=sha(formal)),design=dict(path=str(design),before='3a13062c782c6da1e5babc20d926d43ba6d87cf516e2aa3cedd60ddc13fc3a9c',after=sha(design)),events=events,status=status,report_helper_error=dict(path=str(R/'p14_scale.supervisor.stderr.txt'),sha256=sha(R/'p14_scale.supervisor.stderr.txt'),rerun=False))
facts['script_after_sha256']=sha(Path(__file__))
save('FINAL_LOCAL_EVIDENCE.json',facts)
assert len(rows)==18 and all(r['expected']==r['actual'] for r in rows)
assert all(r['expected']==r['actual'] for r in old)
assert len(retained)==2 and all(r['expected']==r['actual'] for r in retained)
assert facts['formal_log']['before']==facts['formal_log']['after']
assert facts['design']['before']==facts['design']['after']
assert before==facts['script_after_sha256']
assert status['pipeline.after.json']['exists'],'pipeline still active'
print(json.dumps(dict(candidate_files=len(rows),old_sources=len(old),retained_failures=len(retained),formal_unchanged=True,design_unchanged=True,pipeline_stopped=status['pipeline.STOP.json']['exists'])))
