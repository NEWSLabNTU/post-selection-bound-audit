"""Single ordinary infrastructure recovery; preserve failed a0006 and completed epochs."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path('/home/thsxw/mtr_formal_241')
OLD=ROOT/'evo_nas_cuda_recovery_20261205'
DEST=ROOT/'evo_nas_cuda_recovery8'
FAILED=ROOT/'runs/cl829-mtr-womd-s20261006-a0007'
FAILED_RUN='b5185e1ff626435fabf72c44b3549b18'
IDENTITY='cl829-mtr-womd-s20261006-a0008'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def binding(p):return {'path':str(p),'sha256':sha(p)}
def write(name,value):
    p=DEST/name
    with p.open('xb') as f:f.write((json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode())
    return binding(p)
def main():
    source=OLD/'MTR_WOMD_S20261006_NAS.json'
    assert sha(source)=='2dfc2826757fcd46ae75fff9fa3f40b7e1595a2abb87930cbccccfb214ca3d09'
    previous=json.loads(source.read_bytes())
    old_receipt=OLD/'TARGET_NAS_PARSE_RECEIPT.json'
    assert sha(old_receipt)=='7f2d9295f34c2fd74d52b7675c6a6a29b80465d520cf6d8d8c9383b459b9fe7d'
    origin=json.loads(old_receipt.read_bytes())[0]['resume']
    work=ROOT/'formal_training_nas_cuda_recovery_20261205/s20261006'
    failed_exit=json.loads((work/'exit.json').read_bytes())
    assert failed_exit['exit_code']!=0 and not list((FAILED/'checkpoints').iterdir())
    events_path=FAILED/'runs'/FAILED_RUN/'run_events.jsonl'
    events=[json.loads(l) for l in events_path.read_bytes().splitlines()]
    stderr=(work/'stderr.txt').read_text()
    assert 'AF_UNIX path too long' in stderr
    steps=FAILED/'runs'/FAILED_RUN/'step_log_rank0.jsonl'
    assert not steps.is_file() or steps.stat().st_size==0
    assert not any(e.get('kind','').startswith('nas_') for e in events)
    failure={'type':'AF_UNIX_path_too_long','completed_epochs':3,'new_training_steps':0,
        'disposition':'Own a0007 startup terminated after UID/PID/start-tick and zero-step checks; short private runtime path fixes this adapter error.'}
    assert origin['epoch']==3 and origin['global_step']==5703
    assert not DEST.exists() and not (ROOT/'runs'/IDENTITY).exists()
    DEST.mkdir(mode=0o700);(DEST/'entry_evo').mkdir(mode=0o700)
    for name,want in previous['fields']['entry_code_sha256']['value'].items():
        p=OLD/'entry_evo'/name;assert sha(p)==want
        with (DEST/'entry_evo'/name).open('xb') as f:f.write(p.read_bytes())
    old_restart=previous['mtr']['restart'];assert sha(Path(old_restart['path']))==old_restart['sha256']
    prior=json.loads(Path(old_restart['path']).read_bytes())
    reg=prior['evidence']['attempt_registration'];assert sha(Path(reg['path']))==reg['sha256']
    registration=json.loads(Path(reg['path']).read_bytes())
    assert registration['attempt_ids'][-1]=='cl829-mtr-womd-s20261006-a0007'
    registration['attempt_ids'].append(IDENTITY)
    attempt_registration=write('registration_s20261006_nas.json',registration)
    restart=write('restart_s20261006_nas.json',{'identity':registration['identity'],'attempt_id':IDENTITY,
        'basis':registration['approved_restart_bases'][2],'training_curve_used':False,
        'replica_migration':prior['replica_migration'],
        'evidence':{'attempt_registration':attempt_registration,'completed_epoch':3,
            'checkpoint_sha256':origin['sha256'],'failed_attempt':'cl829-mtr-womd-s20261006-a0007',
            'failed_exit':failed_exit,'failure_events':binding(events_path),
            'failed_stderr':binding(work/'stderr.txt'),'failure':failure,
            'parent_config':binding(source),'disposition':'Fix own a0007 startup path adapter with short private runtime directory. Resume epoch-3 checkpoint; completed epochs credited; no science/native-entry code change or training restart loop.'}})
    appbind=previous['fields']['formal_run_application']['value'];assert sha(Path(appbind['path']))==appbind['sha256']
    app=json.loads(Path(appbind['path']).read_bytes())
    mine,=[r for r in app['runs'] if r['run_identity']=='cl829-mtr-womd-s20261006-a0007']
    mine.update(run_identity=IDENTITY,output_dir=str(ROOT/'runs'/IDENTITY),
        controlled_stop={'control_path':str(ROOT/'control/cl829-mtr-womd-s20261006/controlled_stop_a0008.json')})
    application=write('application_nas.json',app)
    documents={}
    for seed in (20261006,20261007,20261008):
        doc=json.loads((OLD/f'MTR_WOMD_S{seed}_NAS.json').read_bytes());f=doc['fields']
        f['formal_run_application']['value']=application
        if seed==20261006:
            for key in ('run_identity','output_dir','controlled_stop'):f[key]['value']=mine[key]
            f['parent_roots']['value']+=[{'root_id':'cl829-mtr-womd-s20261006-a0007','path':str(FAILED),'lineage_sha256':sha(FAILED/'RUN_LINEAGE.jsonl')}]
            if (FAILED/'verification_records.jsonl').is_file():
                f['verification_roots']['value'].append(binding(FAILED/'verification_records.jsonl'))
            doc['mtr']['restart']=restart
            doc['mtr']['mount_status_path']=str(ROOT/'control/cl829-mtr-womd-s20261006/mount_lost_a0008.json')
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
