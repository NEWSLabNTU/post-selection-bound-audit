"""Save CL562 small-only derivatives and diffs; never imports/runs the fixtures."""
from pathlib import Path
import datetime,difflib,hashlib,json
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl560';D=C/'small_draft';R=C/'records'
R.mkdir(exist_ok=True);D.mkdir(exist_ok=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=True,indent=2)
def text(p,s):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
before={str(p):sha(p) for p in [Path(__file__),*list((O/'p14_draft').glob('*.py')),O/'p14_native_driver.py',O/'p14_lock_holder.py']}
save(R/'source_preparation.before.json',dict(at=datetime.datetime.now().isoformat(),scripts=before))
changes=[]
def put(old,new,body,reason):
    original=old.read_text(encoding='utf-8');text(new,body)
    diff=''.join(difflib.unified_diff(original.splitlines(True),body.splitlines(True),fromfile=str(old),tofile=str(new)))
    text(R/(new.name+'.diff'),diff);changes.append(dict(old=str(old),old_sha256=sha(old),new=str(new),new_sha256=sha(new),reason=reason,diff=str(R/(new.name+'.diff'))))
common=(O/'p14_draft/p14_common.py').read_text(encoding='utf-8')
common=common.replace("a.get('cl308_window_released') is not True","a.get('small_fixture_during_cl308_authorized') is not True")
common=common.replace("if a['payload_manifest_sha256']", "if a.get('ruling_sha256')!='5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f':raise ValueError('CL562 authority differs')\n    if plan['cases']!=['F1','F2']:raise ValueError('only small F cases authorized')\n    if a['training_watch']!=load(root/'production_config.json')['training_watch']:raise ValueError('original training binding differs')\n    if a['payload_manifest_sha256']")
common=common.replace("elif args[2]&flags", "elif p.resolve().is_relative_to(Path('/home/thsxw/cl131/cl286_noise_controls_data')):reason='real prediction root forbidden for small bundle'\n            elif args[2]&flags")
common=common.replace("if shutil.disk_usage(bundle_root()).free<cfg['free_bytes']:raise ValueError('capacity below 1 TB')", "available=shutil.disk_usage(bundle_root()).free\n    print('P14_CAPACITY '+json.dumps(dict(observed_free_bytes=available,expected_minimum_bytes=cfg['free_bytes'])),flush=True)\n    if available<cfg['free_bytes']:raise ValueError('capacity below 1 TB; observed='+str(available))")
put(O/'p14_draft/p14_common.py',D/'p14_common.py',common,'CL562 small-only authority; original training config; forbid real predictions; print capacity raw bytes. Scientific assertions unchanged.')
roles='''"""CL562 small synthetic teacher only; no full-scale teacher or prediction root."""
from pathlib import Path
def make_roles(cfg,binding):
    if cfg['p14']['case'] not in ('F1','F2'):raise ValueError('N not authorized')
    import fixture_distinct_scorers as F
    F.HERE=Path(__file__).parent/'amendment04';F.TASK=Path(__file__).parent;F.WORKSPACE=Path(__file__).parent
    roles=F.MemoryRoles(cfg,binding);roles.synthetic=True
    return roles
'''
put(O/'p14_draft/p14_roles.py',D/'p14_roles.py',roles,'Remove all N-only roles; preserve MemoryRoles construction for F1/F2.')
runtime=(O/'p14_draft/p14_runtime.py').read_text(encoding='utf-8')
runtime=runtime.replace(";exchange=T.FileJournal.exchange",'')
start=runtime.index('    def deadline(');end=runtime.index('    from multiprocessing.process',start)
runtime=runtime[:start]+"    T.run_truth_stage=synthetic;T.persist_raw_gains=raw;T.detached_argv=argv\n"+runtime[end:]
runtime=runtime.replace("def deny(*a,**k):raise AssertionError('P14 real HDF5/H5Truth forbidden')", "def deny(*a,**k):\n        print('P14_DENIED HDF5/H5Truth sentinel',file=sys.stderr,flush=True);raise AssertionError('P14 real HDF5/H5Truth forbidden')")
put(O/'p14_draft/p14_runtime.py',D/'p14_runtime.py',runtime,'Remove N-only ACK injection; preserve external production entry and writer instrumentation; print sentinel refusal.')
prepare=(O/'p14_draft/p14_prepare_remote.py').read_text(encoding='utf-8')
prepare=prepare.replace('from p14_roles import FullRoles\n','').replace('from cl286_preflight import training_epoch_check\n','')
prepare=prepare.replace("cfg['p14']=dict(case=case.name,prediction_data=cfg['paths']['data'],reference_fixture=plan['small_reference_root'])", "cfg['p14']=dict(case=case.name,reference_fixture=plan['small_reference_root'])\n    if case.name not in ('F1','F2'):raise ValueError('N not authorized')")
start=prepare.index('def save_t1(');end=prepare.index('def build_small(',start);prepare=prepare[:start]+prepare[end:]
prepare=prepare.replace("prod=base_config(case);real=load(ROOT/'production_config.json')", "prod=base_config(case);real=load(ROOT/'production_config.json')\n    import h5py\n    def deny(*a,**k):\n        print('P14_DENIED preparation HDF5',file=sys.stderr,flush=True);raise AssertionError('real HDF5 forbidden')\n    h5py.File=deny")
prepare=prepare.replace("prod=base_config(ROOT/'N');",'')
prepare=prepare.replace("for name in ('N','F1','F2'):","for name in ('F1','F2'):")
prepare=prepare.replace("cfg,binding=build_full(case) if name=='N' else build_small(case)","cfg,binding=build_small(case)")
put(O/'p14_draft/p14_prepare_remote.py',D/'p14_prepare_remote.py',prepare,'Only build F1/F2; no N preparation, prediction reads, baseline worker, U32 or training monitor. Keep training_watch original as authorized.')
for name in ('p14_entry.py','p14_writer.py'):
    put(O/'p14_draft'/name,D/name,(O/'p14_draft'/name).read_text(encoding='utf-8'),'Byte-preserved functional source; new root only. Writer faults and clear_refs behavior unchanged.')
compare=(O/'p14_draft/p14_compare.py').read_text(encoding='utf-8')
compare=compare.replace("order=['A1'", "assert case in ('F1','F2')\n    order=['A1'")
compare=compare.replace("result=dict(passed=True", "print('P14_OBSERVED '+json.dumps(dict(role_counts=receipts,expected_roles=order,expected_opens_closes=1,expected_gets=dict(A=cfg['replaceable'],BC=cfg['windows']),expected_crosses=6)),flush=True)\n    result=dict(passed=True")
put(O/'p14_draft/p14_compare.py',D/'p14_compare.py',compare,'Restrict accepted case labels, print actual counts/expectations; all prior comparisons and numeric assertions retained.')
driver=(O/'p14_native_driver.py').read_text(encoding='utf-8')
driver=driver.replace("'p14_payload'","'p14_small_payload_cl562'").replace("'p14_upload.py'","'p14_upload_small_cl562.py'").replace("'p14_lock_holder.py'","'p14_lock_small_cl562.py'").replace("'p14_future_records'","'small_run_records'")
driver=driver.replace("a.get('cl308_window_released') is True", "a.get('small_fixture_during_cl308_authorized') is True and a.get('ruling_sha256')=='5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f'")
driver=driver.replace("assert os.name=='nt'", "assert plan['cases']==['F1','F2'] and a['training_watch']==load(payload/'production_config.json')['training_watch']\n    assert os.name=='nt'")
driver=driver.replace("withholding=name=='N'","withholding=False")
start=driver.index("        if name=='N':\n            assert first==1;");end=driver.index("        assert final['terminal']['status']=='completed'",start)
driver=driver[:start]+"        assert first==0;final=load(task/'truth_run_01/remote_final_status.json')\n"+driver[end:]
start=driver.index("        if name=='N':\n            conn=");end=driver.index("        result=parsed(",start);driver=driver[:start]+driver[end:]
driver=driver.replace("choices=('N','F1','F2')","choices=('F1','F2')").replace("==['N','F1','F2']","==['F1','F2']").replace("cases=['N','F1','F2']","cases=['F1','F2']")
# Extraction from real native journal copies and exactly one pure-function missing-field probe.
anchor="        assert result['passed'];save(rec/'NATIVE_RESULT.json'"
addition="""        lines=log.read_text(encoding='utf-8').splitlines();products=[]
        for role in ('A1','A2','A3'):
            receipt=next(r['receipt']['payload'] for r in final['receipts'] if r['receipt']['role']==role)
            target=next(line for line in CT.receipt_text(receipt).splitlines() if line.startswith('\\u4ea7\\u7269\\uff1a'))
            matches=[dict(line_number=i+1,text=line) for i,line in enumerate(lines) if line==target];assert len(matches)==1
            expected='\\u9010\\u6b21\\u6536\\u76ca\\u6587\\u4ef6\\uff1a' if name=='F2' and role in ('A2','A3') else '\\u672a\\u5199\\u6210\\uff1b\\u539f\\u56e0\\uff1a'
            assert expected in target
            if name=='F2' and role in ('A2','A3'):
                raw=receipt['raw_gains'];assert all(str(raw[k]) in target for k in ('path','bytes','sha256'))
            products.append(dict(role=role,source=str(log),expected=expected,observed=matches[0]))
        save(rec/'RECEIPT_TEXT_LINES.json',products)
        if name=='F2':
            missing=copy.deepcopy(final['receipts'][0]['receipt']['payload']);del missing['raw_gains']
            rendered=CT.receipt_text(missing);line=next(x for x in rendered.splitlines() if x.startswith('\\u4ea7\\u7269\\uff1a'))
            expected='\\u672a\\u5c1d\\u8bd5\\uff08\\u89d2\\u8272\\u672a\\u5b8c\\u6210\\u6216\\u7ea6\\u7b80\\u7ed3\\u679c\\u672a\\u843d\\u76d8\\uff09';assert expected in line
            save(rec/'RECEIPT_MISSING_RAW_PURE.json',dict(source='F2 A1 retained payload, raw_gains key removed',candidate_sha256=sha(code/'cl286_controller.py'),observed=line,expected=expected,pure_function_calls=1,ssh_calls=0))
"""
assert anchor in driver;driver=driver.replace(anchor,addition+anchor)
put(O/'p14_native_driver.py',C/'p14_small_native_cl562.py',driver,'Only F1/F2; new authority and roots; omit N/resume/negative runs; add required line208 exact journal extracts and single pure missing-field call.')
put(O/'p14_lock_holder.py',C/'p14_lock_small_cl562.py',(O/'p14_lock_holder.py').read_text(encoding='utf-8'),'Retained unchanged in small bundle identity; not executed (N-only negative test removed).')
save(R/'SOURCE_CHANGES.json',changes);after={p:sha(Path(p)) for p in before};save(R/'source_preparation.after.json',dict(scripts=after,unchanged=before==after));assert before==after
print(json.dumps(dict(saved=len(changes),changes=changes),ensure_ascii=True))
