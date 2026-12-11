"""Single ordinary infrastructure recovery; preserve failed zero-step a0014 and completed epochs."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path('/home/thsxw/mtr_formal_241')
OLD=ROOT/'evo_nas_cuda_recovery14'
DEST=ROOT/'evo_nas_cuda_recovery15'
FAILED=ROOT/'runs/cl829-mtr-womd-s20261006-a0014'
FAILED_RUN='97dbd2c15f464a258e0f4df19c36c978'
IDENTITY='cl829-mtr-womd-s20261006-a0015'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def binding(p):return {'path':str(p),'sha256':sha(p)}
def write(name,value):
    p=DEST/name
    with p.open('xb') as f:f.write((json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode())
    return binding(p)
def main():
    source=OLD/'MTR_WOMD_S20261006_NAS.json'
    assert sha(source)=='bdabe3931d8ea88abdc2270fc052972b7521de79922948c11fa1b40e2e8808e2'
    previous=json.loads(source.read_bytes())
    old_receipt=OLD/'TARGET_NAS_PARSE_RECEIPT.json'
    assert sha(old_receipt)=='f377e0ee434a07087459316607bd6396cc3dd3fdeed14e4e9c7552a5c7f9b32c'
    origin=json.loads(old_receipt.read_bytes())[0]['resume']
    work=ROOT/'fr14/s20261006'
    failed_exit=json.loads((work/'exit.json').read_bytes())
    assert failed_exit['exit_code']==1 and not list((FAILED/'checkpoints').iterdir())
    events_path=FAILED/'runs'/FAILED_RUN/'run_events.jsonl'
    events=[json.loads(l) for l in events_path.read_bytes().splitlines()]
    failure,=[e for e in events if e.get('kind')=='run_failed']
    assert failure['completed_epochs']==35 and failure['type']=='OutOfMemoryError' and failure['last_complete_checkpoint'] is None
    assert 'CUDA out of memory' in failure['message'] and 'CUDA out of memory' in (work/'stderr.txt').read_text()
    steps=FAILED/'runs'/FAILED_RUN/'step_log_rank0.jsonl'
    assert not steps.is_file() or steps.stat().st_size==0
    assert not any(e.get('kind','').startswith('nas_') for e in events)
    assert origin['root_id']=='cl829-mtr-womd-s20261006-a0013' and origin['epoch']==35 and origin['global_step']==66535
    assert origin['sha256']=='50ff871fc68564f9eaf3bd4b1f2939dd56b99de12b1670e0bf48cd8d5f89f208'
    local_receipt=Path(origin['checkpoint']+'.tensor_digests.json')
    receipt=json.loads(local_receipt.read_bytes())
    assert Path(origin['checkpoint']).stat().st_size==Path(receipt['replica']).stat().st_size
    assert local_receipt.read_bytes()==Path(receipt['replica']+'.tensor_digests.json').read_bytes()
    assert not DEST.exists() and not (ROOT/'runs'/IDENTITY).exists()
    DEST.mkdir(mode=0o700);(DEST/'entry_evo').mkdir(mode=0o700)
    for name,want in previous['fields']['entry_code_sha256']['value'].items():
        p=OLD/'entry_evo'/name;assert sha(p)==want
        with (DEST/'entry_evo'/name).open('xb') as f:f.write(p.read_bytes())
    old_restart=previous['mtr']['restart'];assert sha(Path(old_restart['path']))==old_restart['sha256']
    prior=json.loads(Path(old_restart['path']).read_bytes())
    reg=prior['evidence']['attempt_registration'];assert sha(Path(reg['path']))==reg['sha256']
    registration=json.loads(Path(reg['path']).read_bytes())
    assert registration['attempt_ids'][-1]=='cl829-mtr-womd-s20261006-a0014'
    registration['attempt_ids'].append(IDENTITY)
    attempt_registration=write('registration_s20261006_nas.json',registration)
    restart=write('restart_s20261006_nas.json',{'identity':registration['identity'],'attempt_id':IDENTITY,
        'basis':registration['approved_restart_bases'][0],'training_curve_used':False,
        'replica_migration':prior['replica_migration'],
        'evidence':{'attempt_registration':attempt_registration,'completed_epoch':35,
            'checkpoint_sha256':origin['sha256'],'failed_attempt':'cl829-mtr-womd-s20261006-a0014',
            'failed_exit':failed_exit,'failure_events':binding(events_path),
            'failed_stderr':binding(work/'stderr.txt'),'failure':failure,
            'parent_config':binding(source),'disposition':'Eighth interruption: a0014 passed GPU1 admission, then ran out of GPU memory at its first batch after another process took GPU1 memory; zero training steps, no checkpoint. Resume complete epoch35 again, repeat incomplete epoch36. Preserve all native code, scientific settings and NAS retry; no automatic training restart loop.'}})
    appbind=previous['fields']['formal_run_application']['value'];assert sha(Path(appbind['path']))==appbind['sha256']
    app=json.loads(Path(appbind['path']).read_bytes())
    mine,=[r for r in app['runs'] if r['run_identity']=='cl829-mtr-womd-s20261006-a0014']
    mine.update(run_identity=IDENTITY,output_dir=str(ROOT/'runs'/IDENTITY),
        controlled_stop={'control_path':str(ROOT/'control/cl829-mtr-womd-s20261006/controlled_stop_a0015.json')})
    application=write('application_nas.json',app)
    documents={}
    for seed in (20261006,20261007,20261008):
        doc=json.loads((OLD/f'MTR_WOMD_S{seed}_NAS.json').read_bytes());f=doc['fields']
        f['formal_run_application']['value']=application
        if seed==20261006:
            for key in ('run_identity','output_dir','controlled_stop'):f[key]['value']=mine[key]
            f['parent_roots']['value']+=[{'root_id':'cl829-mtr-womd-s20261006-a0014','path':str(FAILED),'lineage_sha256':sha(FAILED/'RUN_LINEAGE.jsonl')}]
            if (FAILED/'verification_records.jsonl').is_file():
                f['verification_roots']['value'].append(binding(FAILED/'verification_records.jsonl'))
            doc['mtr']['restart']=restart
            doc['mtr']['mount_status_path']=str(ROOT/'control/cl829-mtr-womd-s20261006/mount_lost_a0015.json')
        documents[seed]=(doc,write(f'MTR_WOMD_S{seed}_NAS.json',doc))
    sys.path.insert(0,str(DEST/'entry_evo'))
    import entry_checkpoint,entry_config,entry_ledger,entry_verification,lineage_check,mtr_runtime
    results=[]
    for seed,(doc,config) in documents.items():
        mode='resume' if seed==20261006 else 'train'
        v=entry_config.resolve({k:value for k,value in doc.items() if k!='mtr'},mode)
        entry_config.check_flow(v,mode,mode);v['mtr']=doc['mtr']
        mtr_runtime.check_options(v,doc['mtr'],mode,{});entry_ledger.load_formal_application(v)
        r={'seed':seed,'mode':mode,'config':config,'resolve':'PASS','check_flow':'PASS','mtr_check_options':'PASS','application_loader':'PASS','replica':doc['mtr']['replica']}
        if seed==20261006:
            science=entry_checkpoint.binding_config_sha256(v)
            assert science=='62db9531ad516569962af558c6aa42f1116d3b300ee781918c9e359822ffefcb'
            view=lineage_check.load_bound_roots(v['parent_roots'])
            row=entry_checkpoint.resolve_resume(view,origin['root_id'],origin['checkpoint'],origin['sha256'],origin['run_id'])
            problems=entry_checkpoint.qualify_row(view,row,{'binding_config_sha256':science,'manifest_sha256':'efbb23349cc9d1c944ad2e80113ac3a8ef9c6fed8ef1c4b7a62ce659ef2cc597'})
            assert not problems,problems
            assert not lineage_check.check_structure(view['rows'])
            entry_verification.load_records(v['verification_roots'])
            r.update(resume=origin,binding_config_sha256=science,scientific_binding_equal_to_parent=True)
        results.append(r)
    write('TARGET_NAS_PARSE_RECEIPT.json',results)
    print('CL829_CUDA_RESUME_PREPARED',json.dumps(results,sort_keys=True))
    print('CL829_CUDA_RESUME_RECEIPT_SHA',sha(DEST/'TARGET_NAS_PARSE_RECEIPT.json'))
if __name__=='__main__':main()
