"""CL564 LOCAL ONLY: derive N-only package, verify pinned identities, compile without execution."""
from pathlib import Path
import base64,datetime,difflib,hashlib,json,traceback
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl560';S=B/'amendment04_revision09_cl562_small';R=C/'records';P=C/'n_payload';D=C/'n_sources'
R.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=True,indent=2)+'\n')
def copy(a,b):
    b.parent.mkdir(parents=True,exist_ok=True)
    with b.open('xb') as f:f.write(a.read_bytes())
def observe(name,value,expected):
    print(json.dumps(dict(name=name,observed=value,expected=expected)),flush=True)
    assert value==expected,name
sources=[*list((O/'p14_draft').glob('*.py')),O/'p14_native_driver.py',O/'p14_lock_holder.py',O/'package_p14_draft.py',Path(__file__)]
before={str(p):sha(p) for p in sources};save(R/'build.before.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),scripts=before));changes=[];error=None
def derived(old,new,body,reason):
    original=old.read_text(encoding='utf-8');write(new,body)
    diff=R/'diffs'/(new.name+'.diff');write(diff,''.join(difflib.unified_diff(original.splitlines(True),body.splitlines(True),fromfile=str(old),tofile=str(new))))
    changes.append(dict(old=str(old),old_sha256=sha(old),new=str(new),new_sha256=sha(new),diff=str(diff),reason=reason))
try:
    ruling=B.parent/'cl564_cl286_f1f2_accepted_n_package/RULING_CL286_F1_F2_ACCEPTED_N_PACKAGE.md'
    observe('CL564 identity',sha(ruling),'834859e308395a7bb76d35db51806a7a2cc9452e8e56e3aa15a32a12549e33e9')
    candroot=B/'amendment04_revision09_candidate_r1';candidate=candroot/'amendment04';expected={}
    reference=B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt'
    for line in reference.read_text(encoding='utf-8').splitlines():
        h,n=line.split('  ',1);p=Path(n)
        if p.is_relative_to(candroot):expected[p.relative_to(candroot).as_posix()]=h
    observed={p.relative_to(candroot).as_posix():sha(p) for p in sorted(candroot.rglob('*')) if p.is_file()}
    for name in sorted(set(expected)|set(observed)):observe('candidate '+name,observed.get(name),expected.get(name))
    save(R/'CANDIDATE_IDENTITY.json',dict(expected=expected,observed=observed,reference=str(reference),reference_sha256=sha(reference)))
    D.mkdir();P.mkdir()
    for p in sorted(candidate.rglob('*')):
        if p.is_file():copy(p,P/'candidate'/p.relative_to(candidate))
    copy(candidate/'config.json',P/'production_config.json');copy(B/'BINDINGS_CL286_TRUTH_v2.json',P/'production_binding.json')
    query=S/'records/READONLY_RESULT.json';facts=load(query);expect={r['seed']:dict(draws_per_share=r['draws_per_share'],npz_bytes=r['expected_uncompressed_npz_bytes'],windows=r['windows'],positive_windows=r['positive_windows']) for r in facts['raw_size']}
    save(P/'RAW_EXPECTATIONS.json',dict(source=str(query),source_sha256=sha(query),seeds=expect))
    print('RAW_EXPECTATIONS '+json.dumps(expect),flush=True)
    common=(O/'p14_draft/p14_common.py').read_text(encoding='utf-8')
    common=common.replace("if a['payload_manifest_sha256']", "if plan['cases']!=['N']:raise ValueError('N-only package')\n    if a['training_watch']!=load(root/'production_config.json')['training_watch']:raise ValueError('original training binding differs')\n    if len(a.get('launch_ruling_sha256',''))!=64 or any(c not in '0123456789abcdef' for c in a['launch_ruling_sha256']):raise ValueError('future launch ruling SHA required')\n    if a['payload_manifest_sha256']")
    common=common.replace("elif args[2]&flags", "elif p.resolve().is_relative_to(Path('/home/thsxw/cl131/cl286_noise_controls_data')) and args[2]&flags:reason='real predictions are read only'\n            elif args[2]&flags")
    common=common.replace("if shutil.disk_usage(bundle_root()).free<cfg['free_bytes']:raise ValueError('capacity below 1 TB')", "available=shutil.disk_usage(bundle_root()).free\n    print('P14_CAPACITY '+json.dumps(dict(observed_free_bytes=available,expected_minimum_bytes=cfg['free_bytes'])),flush=True)\n    if available<cfg['free_bytes']:raise ValueError('capacity below 1 TB; observed='+str(available))")
    derived(O/'p14_draft/p14_common.py',D/'p14_common.py',common,'N-only gate; future launch ruling required; original training binding; real prediction opens read only; print capacity.')
    roles=(O/'p14_draft/p14_roles.py').read_text(encoding='utf-8');roles=roles[:roles.index('def make_roles(')]+"def make_roles(cfg,binding):\n    if cfg['p14']['case']!='N':raise ValueError('N only')\n    return FullRoles(cfg,binding)\n"
    derived(O/'p14_draft/p14_roles.py',D/'p14_roles.py',roles,'FullRoles retained; remove small fixture factory.')
    prepare=(O/'p14_draft/p14_prepare_remote.py').read_text(encoding='utf-8')
    start=prepare.index('def build_small(');end=prepare.index('def publish_case(',start);prepare=prepare[:start]+prepare[end:]
    prepare=prepare.replace("reference_fixture=plan['small_reference_root']","raw_expectations=load(ROOT/'RAW_EXPECTATIONS.json')['seeds']")
    prepare=prepare.replace("cfg['training_watch']=a['training_watch']","cfg['training_watch']=load(ROOT/'production_config.json')['training_watch']")
    prepare=prepare.replace("for name in ('N','F1','F2'):","for name in ('N',):").replace("cfg,binding=build_full(case) if name=='N' else build_small(case)","cfg,binding=build_full(case)")
    prepare=prepare.replace("h5py.File=lambda *a,**k:(_ for _ in ()).throw(RuntimeError('real HDF5 forbidden'))", "def deny(*a,**k):\n        print('P14_DENIED baseline HDF5',file=sys.stderr,flush=True);raise RuntimeError('real HDF5 forbidden')\n    h5py.File=deny")
    derived(O/'p14_draft/p14_prepare_remote.py',D/'p14_prepare_remote.py',prepare,'N preparation only; preserve three baselines/U32/monitor; expected values from accepted query; original training config.')
    runtime=(O/'p14_draft/p14_runtime.py').read_text(encoding='utf-8').replace("def deny(*a,**k):raise AssertionError('P14 real HDF5/H5Truth forbidden')", "def deny(*a,**k):\n        print('P14_DENIED HDF5/H5Truth sentinel',file=sys.stderr,flush=True);raise AssertionError('P14 real HDF5/H5Truth forbidden')")
    derived(O/'p14_draft/p14_runtime.py',D/'p14_runtime.py',runtime,'Keep C1 generation-one timeout and entry adaptations; print sentinel refusal.')
    for name in ('p14_entry.py','p14_writer.py','p14_capture.py'):derived(O/'p14_draft'/name,D/name,(O/'p14_draft'/name).read_text(encoding='utf-8'),'Retain reviewed implementation; N selects no fault.')
    comp=(O/'p14_draft/p14_compare.py').read_text(encoding='utf-8')
    comp=comp.replace("order=['A1'", "assert case=='N'\n    expected_sizes=[]\n    order=['A1'")
    comp=comp.replace("raw=receipt['raw_gains'];fault=", "wanted=cfg['p14']['raw_expectations'][seed]\n        raw=receipt['raw_gains'];fault=")
    comp=comp.replace("assert item['draws']==len(g);by_id=", "print('P14_DRAWS '+json.dumps(dict(role=role,method=method,index=index,observed=len(g),expected=wanted['draws_per_share'])),flush=True)\n                    assert len(g)==wanted['draws_per_share']\n                    assert item['draws']==len(g);by_id=")
    comp=comp.replace("evidence.append(dict(role=role,fault=None", "expected_sizes.append(dict(role=role,observed=raw['bytes'],expected=wanted['npz_bytes'],all_slices_passed=True))\n            print('P14_EXPECTED_BYTES '+json.dumps(expected_sizes[-1]),flush=True)\n            evidence.append(dict(role=role,fault=None")
    start=comp.index("        if case!='N':");end=comp.index("    result=dict(",start)
    comp=comp[:start]+"    write_new(ROOT/'N_EXPECTATIONS.json',dict(expected_sizes=expected_sizes,all_slices_passed=True))\n    assert all(r['observed']==r['expected'] for r in expected_sizes),'NPZ byte-model mismatch; preserve outputs for review'\n"+comp[end:]
    comp=comp.replace("normalization='F1/F2: compare all top-level science fields exactly; exclude only source_identities and access metadata; separately compare all declared access counts/status/role/seed. Reduced scalar payloads compare byte-for-byte to saved P2 normal fixture.'", "normalization='N: all raw slices equal reduced scalars; exact draws and NPZ bytes from accepted query'")
    derived(O/'p14_draft/p14_compare.py',D/'p14_compare.py',comp,'N only; retain complete 3x8x2455 reductions and nonempty P32. Add printed draws/bytes from query; finish all slices before reporting byte-model mismatch.')
    driver=(O/'p14_native_driver.py').read_text(encoding='utf-8').replace("'p14_payload'","'n_payload'").replace("'p14_upload.py'","'p14_upload_n.py'").replace("'p14_future_records'","'n_future_records'")
    driver=driver.replace("choices=('N','F1','F2')","choices=('N',)").replace("==['N','F1','F2']","==['N']").replace("cases=['N','F1','F2']","cases=['N']")
    driver=driver.replace("assert os.name=='nt'", "assert plan['cases']==['N'] and a['training_watch']==load(payload/'production_config.json')['training_watch']\n    assert len(a.get('launch_ruling_sha256',''))==64 and all(c in '0123456789abcdef' for c in a['launch_ruling_sha256'])\n    assert os.name=='nt'")
    derived(O/'p14_native_driver.py',C/'p14_native_driver.py',driver,'N-only CLI/plan and fresh roots; keep same-ID continuation, raw identity capture and both negative journal cases; future approval required.')
    derived(O/'p14_lock_holder.py',C/'p14_lock_holder.py',(O/'p14_lock_holder.py').read_text(encoding='utf-8'),'Retain native four-second isolated lock negative.')
    for p in D.glob('*.py'):copy(p,P/p.name)
    cfg=load(P/'production_config.json');plan=dict(remote_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl564_p14_n_01',local_roots={'N':str(B/'p14nc564_01')},formal_log=str(B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'),target=cfg['desktop']['target'],desktop_ssh=cfg['desktop']['ssh'],desktop_python=cfg['desktop']['python'],server_python=cfg['launch']['python'],cases=['N'],status='LOCAL REVIEW ONLY; no approval file; no upload/preparation/run authorized',raw_expectation_source=dict(path=str(query),sha256=sha(query)),training_watch=cfg['training_watch'],estimates=dict(sequence_seconds=30161.337489,three_baselines_seconds=1909.598976,sequence_bytes_excluding_raw=2904495600,three_baselines_bytes=475238629*3,raw_bytes=sum(r['npz_bytes'] for r in expect.values()),basis='CL540 full-scale h measurements reproduced in CL560 design; raw bytes from CL562 accepted metadata query',planning_hours=[14,24],excludes=['input hashing about 133 GB','U32 generation','raw comparison','queueing/shared I/O','ack waits and negative cases']))
    save(P/'PLAN.json',plan);save(C/'PLAN.json',plan)
    manifest={p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()};save(P/'PAYLOAD_MANIFEST.json',manifest)
    members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in sorted(P.rglob('*')) if p.is_file()}
    oldpack=(O/'package_p14_draft.py').read_text(encoding='utf-8');template=oldpack.split("uploader='''",1)[1].split("'''.replace",1)[0]
    template=template.replace("now=datetime.datetime.now", "assert len(a.get('launch_ruling_sha256',''))==64 and all(c in '0123456789abcdef' for c in a['launch_ruling_sha256'])\n    now=datetime.datetime.now")
    template=template.replace("assert hashlib.sha256(data['PAYLOAD_MANIFEST.json'])", "assert json.loads(data['PLAN.json'])['cases']==['N']\n    assert a['training_watch']==json.loads(data['production_config.json'])['training_watch']\n    assert hashlib.sha256(data['PAYLOAD_MANIFEST.json'])")
    uploader=template.replace('__MEMBERS__',repr(members)).replace('__ROOT__',repr(plan['remote_root']));write(C/'p14_upload_n.py',uploader)
    write(R/'diffs/uploader_template.diff',''.join(difflib.unified_diff(oldpack.split("uploader='''",1)[1].split("'''.replace",1)[0].splitlines(True),template.splitlines(True),fromfile='CL560 embedded uploader template',tofile='CL564 embedded uploader template')))
    write(R/'diffs/build_n_package.py.diff',''.join(difflib.unified_diff(oldpack.splitlines(True),Path(__file__).read_text(encoding='utf-8').splitlines(True),fromfile=str(O/'package_p14_draft.py'),tofile=str(Path(__file__)))))
    compiled=[]
    for p in sorted(set(P.rglob('*.py'))|set(D.glob('*.py'))|{Path(__file__),C/'p14_native_driver.py',C/'p14_lock_holder.py',C/'p14_upload_n.py'}):
        compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p),observed='syntax valid',expected='syntax valid',executed=False))
    save(R/'STATIC_COMPILE.json',dict(passed=True,files=compiled));save(R/'SOURCE_CHANGES.json',changes)
    for name,value in expected.items():observe('candidate after '+name,sha(candroot/name),value)
    observe('no approval file',[str(p) for p in C.rglob('*APPROVAL*')],[])
    save(R/'BUILD_RESULT.json',dict(passed=True,candidate_files=len(expected),package_candidate_files=sum(n.startswith('amendment04/') for n in expected),compiled=len(compiled),payload_files=len(manifest),manifest_sha256=sha(P/'PAYLOAD_MANIFEST.json'),uploader_sha256=sha(C/'p14_upload_n.py'),driver_sha256=sha(C/'p14_native_driver.py'),approval_generated=False,server_connections=0,execution=False,plan=plan))
    print('BUILD_RESULT '+json.dumps(load(R/'BUILD_RESULT.json')),flush=True)
except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
finally:
    after={p:sha(p) for p in before};save(R/'build.after.json',dict(scripts=after,unchanged=before==after,error=error));assert before==after
