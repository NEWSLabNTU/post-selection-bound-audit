"""Single ordinary infrastructure recovery; preserve failed a0012 and completed epochs."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path('/home/thsxw/mtr_formal_241')
OLD=ROOT/'evo_nas_cuda_recovery12'
DEST=ROOT/'evo_nas_cuda_recovery13'
FAILED=ROOT/'runs/cl829-mtr-womd-s20261006-a0012'
FAILED_RUN='e36f713e75f247e68ddb8d4f6d3fb0f2'
IDENTITY='cl829-mtr-womd-s20261006-a0013'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def binding(p):return {'path':str(p),'sha256':sha(p)}
def write(name,value):
    p=DEST/name
    with p.open('xb') as f:f.write((json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode())
    return binding(p)
def main():
    source=OLD/'MTR_WOMD_S20261006_NAS.json'
    assert sha(source)=='f7816bcbbe742307d15bd969a669421fb1e06e10b72c006ec683e4fb3b685fa1'
    previous=json.loads(source.read_bytes())
    old_receipt=OLD/'TARGET_NAS_PARSE_RECEIPT.json'
    assert sha(old_receipt)=='2ad0883c904224a8b2a7bf662fa716588646c9d4c8d862ae5118628bb436a83d'
    work=ROOT/'fr12/s20261006'
    failed_exit=json.loads((work/'exit.json').read_bytes())
    assert failed_exit['exit_code']==1
    events_path=FAILED/'runs'/FAILED_RUN/'run_events.jsonl'
    events=[json.loads(l) for l in events_path.read_bytes().splitlines()]
    failure,=[e for e in events if e.get('kind')=='run_failed']
    assert failure['completed_epochs']==30 and failure['type']=='AcceleratorError'
    assert 'the launch timed out and was terminated' in failure['message']
    rows=[json.loads(l) for l in (FAILED/'RUN_LINEAGE.jsonl').read_bytes().splitlines()]
    checkpoint=rows[-1]
    assert checkpoint['kind']=='checkpoint_complete' and checkpoint['epoch']==30 and checkpoint['global_step']==57030
    assert checkpoint['checkpoint_sha256']=='eded0feafccf6997e2572a0d5b22277ddacd5ce607527dc5117369d165a5b32a'
    assert checkpoint['checkpoint_sha256']==failure['last_complete_checkpoint']['checkpoint_sha256']
    assert not list((FAILED/'checkpoints').glob('epoch=031*'))
    origin={'root_id':checkpoint['root_id'],'run_id':checkpoint['run_id'],'checkpoint':checkpoint['checkpoint_path'],
        'sha256':checkpoint['checkpoint_sha256'],'epoch':30,'global_step':57030}
    local_receipt=Path(origin['checkpoint']+'.tensor_digests.json')
    receipt=json.loads(local_receipt.read_bytes())
    assert Path(origin['checkpoint']).stat().st_size==Path(receipt['replica']).stat().st_size
    assert local_receipt.read_bytes()==Path(receipt['replica']+'.tensor_digests.json').read_bytes()
    last_archive=[e for e in events if e.get('kind')=='nas_archive_complete'][-1]
    assert last_archive['checkpoint']==origin['checkpoint']
    assert last_archive['attempts']==1
    assert not DEST.exists() and not (ROOT/'runs'/IDENTITY).exists()
    DEST.mkdir(mode=0o700);(DEST/'entry_evo').mkdir(mode=0o700)
    for name,want in previous['fields']['entry_code_sha256']['value'].items():
        p=OLD/'entry_evo'/name;assert sha(p)==want
        with (DEST/'entry_evo'/name).open('xb') as f:f.write(p.read_bytes())
    old_restart=previous['mtr']['restart'];assert sha(Path(old_restart['path']))==old_restart['sha256']
    prior=json.loads(Path(old_restart['path']).read_bytes())
    reg=prior['evidence']['attempt_registration'];assert sha(Path(reg['path']))==reg['sha256']
    registration=json.loads(Path(reg['path']).read_bytes())
    assert registration['attempt_ids'][-1]=='cl829-mtr-womd-s20261006-a0012'
    registration['attempt_ids'].append(IDENTITY)
    attempt_registration=write('registration_s20261006_nas.json',registration)
    restart=write('restart_s20261006_nas.json',{'identity':registration['identity'],'attempt_id':IDENTITY,
        'basis':registration['approved_restart_bases'][0],'training_curve_used':False,
        'replica_migration':prior['replica_migration'],
        'evidence':{'attempt_registration':attempt_registration,'completed_epoch':30,
            'checkpoint_sha256':origin['sha256'],'failed_attempt':'cl829-mtr-womd-s20261006-a0012',
            'failed_exit':failed_exit,'failure_events':binding(events_path),
            'failed_stderr':binding(work/'stderr.txt'),'failure':failure,
            'parent_config':binding(source),'disposition':'Sixth CUDA launch-timeout interruption at a different position; resume complete epoch30, repeat incomplete epoch31. Preserve all native code, scientific settings and NAS retry. Underlying timeout cause remains unconfirmed; no automatic training restart loop.'}})
    appbind=previous['fields']['formal_run_application']['value'];assert sha(Path(appbind['path']))==appbind['sha256']
    app=json.loads(Path(appbind['path']).read_bytes())
    mine,=[r for r in app['runs'] if r['run_identity']=='cl829-mtr-womd-s20261006-a0012']
    mine.update(run_identity=IDENTITY,output_dir=str(ROOT/'runs'/IDENTITY),
        controlled_stop={'control_path':str(ROOT/'control/cl829-mtr-womd-s20261006/controlled_stop_a0013.json')})
    application=write('application_nas.json',app)
    documents={}
    for seed in (20261006,20261007,20261008):
        doc=json.loads((OLD/f'MTR_WOMD_S{seed}_NAS.json').read_bytes());f=doc['fields']
        f['formal_run_application']['value']=application
        if seed==20261006:
            for key in ('run_identity','output_dir','controlled_stop'):f[key]['value']=mine[key]
            f['parent_roots']['value']+=[{'root_id':'cl829-mtr-womd-s20261006-a0012','path':str(FAILED),'lineage_sha256':sha(FAILED/'RUN_LINEAGE.jsonl')}]
            if (FAILED/'verification_records.jsonl').is_file():
                f['verification_roots']['value'].append(binding(FAILED/'verification_records.jsonl'))
            doc['mtr']['restart']=restart
            doc['mtr']['mount_status_path']=str(ROOT/'control/cl829-mtr-womd-s20261006/mount_lost_a0013.json')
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
