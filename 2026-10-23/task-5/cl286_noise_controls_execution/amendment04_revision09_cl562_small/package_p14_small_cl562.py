"""CL562 one packaging attempt: compare every relative path/hash, then syntax compile.
CL560 failure was an incorrect directory count (18 vs 16); root is unchanged.
New payload only; no writes into any previous delivery, no network or fixture execution.
"""
from pathlib import Path
import base64,datetime,difflib,hashlib,json,traceback
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';D=C/'small_draft';P=C/'p14_small_payload_cl562';O=B/'amendment04_revision09_cl560'
RULING='5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=True,indent=2);f.write('\n')
def copied(src,dst):
    dst.parent.mkdir(parents=True,exist_ok=True)
    with dst.open('xb') as f:f.write(src.read_bytes())
    assert sha(src)==sha(dst)
files=[Path(__file__),C/'p14_small_native_cl562.py',C/'p14_lock_small_cl562.py',*D.glob('*.py')];before={str(p):sha(p) for p in files}
save(R/'small_package.before.json',dict(at=datetime.datetime.now().isoformat(),scripts=before));error=None
try:
    candidate=B/'amendment04_revision09_candidate_r1/amendment04';reference=B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt';expected={}
    for line in reference.read_text(encoding='utf-8').splitlines():
        digest,name=line.split('  ',1);path=Path(name)
        if path.is_relative_to(candidate):expected[path.relative_to(candidate).as_posix()]=digest
    observed={p.relative_to(candidate).as_posix():sha(p) for p in sorted(candidate.rglob('*')) if p.is_file()}
    rows=[dict(relative_path=k,expected=expected.get(k),observed=observed.get(k),equal=expected.get(k)==observed.get(k)) for k in sorted(set(expected)|set(observed))]
    result=dict(reference=str(reference),reference_sha256=sha(reference),candidate=str(candidate),expected_count=len(expected),observed_count=len(observed),rows=rows)
    save(R/'SMALL_CANDIDATE_IDENTITY.json',result);print('CANDIDATE_IDENTITY '+json.dumps(result),flush=True)
    assert expected and observed==expected,'candidate relative path/hash mismatch'
    P.mkdir()
    for name in observed:copied(candidate/name,P/'candidate'/name)
    copied(candidate/'config.json',P/'production_config.json')
    copied(B/'amendment04_revision08_checks/test_sources/fixture_distinct_scorers.py',P/'fixture_distinct_scorers.py')
    for p in sorted(D.glob('*.py')):copied(p,P/p.name)
    cfg=json.loads((P/'production_config.json').read_bytes())
    plan=dict(remote_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl562_p14_small_01',small_reference_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01',local_roots={n:str(B/('p14'+n.lower()+'c562_01')) for n in ('F1','F2')},formal_log=str(B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'),target=cfg['desktop']['target'],desktop_ssh=cfg['desktop']['ssh'],desktop_python=cfg['desktop']['python'],server_python=cfg['launch']['python'],cases=['F1','F2'],authority_sha256=RULING,N_authorized=False)
    save(P/'PLAN.json',plan)
    manifest={p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()};save(P/'PAYLOAD_MANIFEST.json',manifest)
    members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in sorted(P.rglob('*')) if p.is_file()}
    uploader='''"""CL562 single-use small F1/F2 upload; no N or CL308 completion claim."""
from pathlib import Path
import base64,datetime,hashlib,json,os,sys
MEMBERS=__MEMBERS__
ROOT=Path(__ROOT__)
def main():
    raw=base64.b64decode(sys.argv[1],validate=True);a=json.loads(raw)
    assert a.get('approved') is True and a.get('small_fixture_during_cl308_authorized') is True
    assert a.get('ruling_sha256')=='5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f'
    now=datetime.datetime.now(datetime.timezone.utc)
    assert datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc'])
    data={n:base64.b64decode(v) for n,v in MEMBERS.items()}
    assert json.loads(data['PLAN.json'])['cases']==['F1','F2']
    assert a['training_watch']==json.loads(data['production_config.json'])['training_watch']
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
    with (C/'p14_upload_small_cl562.py').open('x',encoding='ascii',newline='\n') as f:f.write(uploader)
    results=[]
    for p in sorted(set(P.rglob('*.py'))|set(D.glob('*.py'))|set(files)|{C/'p14_upload_small_cl562.py'}):
        compile(p.read_bytes(),str(p),'exec');results.append(dict(path=str(p),sha256=sha(p),observed='syntax compiled without import/execution',expected='valid Python syntax'))
    save(R/'SMALL_STATIC_COMPILE.json',dict(passed=True,files=results,executed_fixture=False,network_calls=0))
    old=O/'package_p14_draft.py'
    with (R/'package_p14_small_cl562.py.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(old.read_text(encoding='utf-8').splitlines(True),Path(__file__).read_text(encoding='utf-8').splitlines(True),fromfile=str(old),tofile=str(Path(__file__)))))
    save(R/'SMALL_PACKAGE_RESULT.json',dict(passed=True,candidate_identity=result,manifest_sha256=sha(P/'PAYLOAD_MANIFEST.json'),uploader_sha256=sha(C/'p14_upload_small_cl562.py'),driver_sha256=sha(C/'p14_small_native_cl562.py'),lock_holder_sha256=sha(C/'p14_lock_small_cl562.py'),compiled_files=len(results),payload_files=len(manifest),N_included=False))
    print('SMALL_PACKAGE_RESULT '+json.dumps(dict(passed=True,compiled=len(results),candidate_files=len(observed),manifest_sha256=sha(P/'PAYLOAD_MANIFEST.json'))),flush=True)
except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc());raise
finally:
    after={p:sha(p) for p in before};save(R/'small_package.after.json',dict(scripts=after,unchanged=before==after,error=error));assert before==after
