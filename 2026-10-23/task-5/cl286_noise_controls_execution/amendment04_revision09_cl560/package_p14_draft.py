"""LOCAL ONLY: package saved draft sources, compile without import, record identity.
No network, subprocess, HDF5, fixture generation or production entry invocation.
"""
from pathlib import Path
import base64,datetime,hashlib,json,traceback
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';P=C/'p14_payload';D=C/'p14_draft'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=True,indent=2);f.write('\n')
def copied(src,dst):
    dst.parent.mkdir(parents=True,exist_ok=True)
    with dst.open('xb') as f:f.write(src.read_bytes())
    assert sha(src)==sha(dst)
before={str(p):sha(p) for p in [Path(__file__),C/'p14_native_driver.py',C/'p14_lock_holder.py',*D.glob('*.py')]}
save(R/'p14_package.before.json',dict(at=datetime.datetime.now().isoformat(),scripts=before,scope='local packaging/static syntax only'))
error=None
try:
    P.mkdir();candidate=B/'amendment04_revision09_candidate_r1/amendment04'
    candidate_files=sorted(p for p in candidate.rglob('*') if p.is_file());assert len(candidate_files)==18
    for p in candidate_files:copied(p,P/'candidate'/p.relative_to(candidate))
    copied(candidate/'config.json',P/'production_config.json');copied(B/'BINDINGS_CL286_TRUTH_v2.json',P/'production_binding.json')
    copied(B/'amendment04_revision08_checks/test_sources/fixture_distinct_scorers.py',P/'fixture_distinct_scorers.py')
    for p in sorted(D.glob('*.py')):copied(p,P/p.name)
    cfg=json.loads((P/'production_config.json').read_bytes())
    plan=dict(remote_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl560_p14_01',small_reference_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01',local_roots={n:str(B/('p14'+n.lower()+'560_01')) for n in ('N','F1','F2')},formal_log=str(B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'),target=cfg['desktop']['target'],desktop_ssh=cfg['desktop']['ssh'],desktop_python=cfg['desktop']['python'],server_python=cfg['launch']['python'],cases=['N','F1','F2'],status='DRAFT ONLY; no execution permission; new approval and CL308 completion required')
    save(P/'PLAN.json',plan)
    manifest={p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()};save(P/'PAYLOAD_MANIFEST.json',manifest)
    members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in sorted(P.rglob('*')) if p.is_file()}
    uploader='''"""DRAFT single-use upload; validates separate approval before creating anything."""
from pathlib import Path
import base64,datetime,hashlib,json,os,sys
MEMBERS=__MEMBERS__
ROOT=Path(__ROOT__)
def main():
    raw=base64.b64decode(sys.argv[1],validate=True);a=json.loads(raw)
    assert a.get('approved') is True and a.get('cl308_window_released') is True
    now=datetime.datetime.now(datetime.timezone.utc)
    assert datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc'])
    data={n:base64.b64decode(v) for n,v in MEMBERS.items()}
    assert hashlib.sha256(data['PAYLOAD_MANIFEST.json']).hexdigest()==a['payload_manifest_sha256']
    assert os.environ['CL286_P14_APPROVAL_SHA']==hashlib.sha256(raw).hexdigest()
    assert os.environ['CL286_P14_BUNDLE']==str(ROOT) and not ROOT.exists()
    for name,value in json.loads(data['PAYLOAD_MANIFEST.json']).items():assert hashlib.sha256(data[name]).hexdigest()==value
    assert os.getpriority(os.PRIO_PROCESS,0)==19
    ROOT.mkdir()
    for name,body in sorted(data.items()):
        p=ROOT/name;assert p.resolve().is_relative_to(ROOT.resolve());p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(body)
    with (ROOT/'APPROVAL.json').open('xb') as f:f.write(raw)
    print('P14_UPLOADED '+json.dumps(dict(root=str(ROOT),files=len(data),approval_sha256=hashlib.sha256(raw).hexdigest())),flush=True)
if __name__=='__main__':main()
'''.replace('__MEMBERS__',repr(members)).replace('__ROOT__',repr(plan['remote_root']))
    with (C/'p14_upload.py').open('x',encoding='ascii',newline='\n') as f:f.write(uploader)
    save(C/'P14_APPROVAL_DRAFT.json',dict(approved=False,cl308_window_released=False,not_before_utc=None,expires_at_utc=None,training_watch=None,formal_log_sha256='017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416',formal_last_number=46,payload_manifest_sha256=sha(P/'PAYLOAD_MANIFEST.json'),uploader_sha256=sha(C/'p14_upload.py'),driver_sha256=sha(C/'p14_native_driver.py'),lock_holder_sha256=sha(C/'p14_lock_holder.py'),note='This false template is not approval. A later ruling must pin reviewed scripts, CL308 completion and a current compatible training watch; never edit this delivered file, save a new approved document.'))
    results=[]
    for p in sorted(set(P.rglob('*.py'))|set(D.glob('*.py'))|{C/'p14_native_driver.py',C/'p14_lock_holder.py',C/'p14_upload.py',Path(__file__)}):
        data=p.read_bytes();compile(data,str(p),'exec');results.append(dict(path=str(p),sha256=sha(p),syntax='compiled without execution'))
    save(R/'P14_STATIC_CHECK.json',dict(passed=True,files=results,executed_draft=False,network_calls=0,production_candidate_files=len(candidate_files)))
    with (C/'SHA256SUMS_P14_DRAFT.txt').open('x',encoding='utf-8',newline='\n') as f:
        for p in sorted(set(P.rglob('*'))|set(D.glob('*.py'))|{C/'p14_native_driver.py',C/'p14_lock_holder.py',C/'p14_upload.py',C/'P14_APPROVAL_DRAFT.json',Path(__file__)}):
            if p.is_file():f.write(sha(p)+'  '+p.as_posix()+'\n')
    print(json.dumps(dict(passed=True,syntax_files=len(results),payload_files=len(manifest),payload_manifest_sha256=sha(P/'PAYLOAD_MANIFEST.json'),draft_manifest_sha256=sha(C/'SHA256SUMS_P14_DRAFT.txt'),executed_p14=False)))
except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
finally:
    after={p:sha(p) for p in before};save(R/'p14_package.after.json',dict(scripts=after,unchanged=before==after,error=error));assert before==after
