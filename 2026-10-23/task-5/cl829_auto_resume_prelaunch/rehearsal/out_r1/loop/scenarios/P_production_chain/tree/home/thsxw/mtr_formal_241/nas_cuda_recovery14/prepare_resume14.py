"""Single ordinary infrastructure recovery; preserve failed a0013 and completed epochs."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path('/home/thsxw/mtr_formal_241')
OLD=ROOT/'evo_nas_cuda_recovery13'
DEST=ROOT/'evo_nas_cuda_recovery14'
FAILED=ROOT/'runs/cl829-mtr-womd-s20261006-a0013'
FAILED_RUN='d3d0196096dad6e9026a4c8128fb7fd8'
IDENTITY='cl829-mtr-womd-s20261006-a0014'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def binding(p):return {'path':str(p),'sha256':sha(p)}
def write(name,value):
    p=DEST/name
    with p.open('xb') as f:f.write((json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode())
    return binding(p)
def main():
    source=OLD/'MTR_WOMD_S20261006_NAS.json'
    assert sha(source)=='d87aa4f0aadf17b191bb6d4912efa924dd597d86d2649a52f85a2e92a7c27d8d'
    previous=json.loads(source.read_bytes())
    old_receipt=OLD/'TARGET_NAS_PARSE_RECEIPT.json'
    assert sha(old_receipt)=='48410d7cbac3658b16e9bbe8a431a1abaf59083e85636213afd4266692c83c79'
    work=ROOT/'fr13/s20261006'
    failed_exit=json.loads((work/'exit.json').read_bytes())
    assert failed_exit['exit_code']==1
    events_path=FAILED/'runs'/FAILED_RUN/'run_events.jsonl'
    events=[json.loads(l) for l in events_path.read_bytes().splitlines()]
    failure,=[e for e in events if e.get('kind')=='run_failed']
    assert failure['completed_epochs']==37 and failure['type']=='AcceleratorError'
    assert 'the launch timed out and was terminated' in failure['message']
    rows=[json.loads(l) for l in (FAILED/'RUN_LINEAGE.jsonl').read_bytes().splitlines()]
    checkpoint=rows[-1]
    assert checkpoint['kind']=='checkpoint_complete' and checkpoint['epoch']==37 and checkpoint['global_step']==70337
    assert checkpoint['checkpoint_sha256']=='2fdcb597a53c171f04913759efa1d2ae5a9fa0aaf38cbd21dab381907b02818a'
    assert checkpoint['checkpoint_sha256']==failure['last_complete_checkpoint']['checkpoint_sha256']
    assert not list((FAILED/'checkpoints').glob('epoch=038*'))
    origin={'root_id':checkpoint['root_id'],'run_id':checkpoint['run_id'],'checkpoint':checkpoint['checkpoint_path'],
        'sha256':checkpoint['checkpoint_sha256'],'epoch':37,'global_step':70337}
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
    assert registration['attempt_ids'][-1]=='cl829-mtr-womd-s20261006-a0013'
    registration['attempt_ids'].append(IDENTITY)
    attempt_registration=write('registration_s20261006_nas.json',registration)
    restart=write('restart_s20261006_nas.json',{'identity':registration['identity'],'attempt_id':IDENTITY,
        'basis':registration['approved_restart_bases'][0],'training_curve_used':False,
        'replica_migration':prior['replica_migration'],
        'evidence':{'attempt_registration':attempt_registration,'completed_epoch':37,
            'checkpoint_sha256':origin['sha256'],'failed_attempt':'cl829-mtr-womd-s20261006-a0013',
            'failed_exit':failed_exit,'failure_events':binding(events_path),
            'failed_stderr':binding(work/'stderr.txt'),'failure':failure,
            'parent_config':binding(source),'disposition':'Seventh CUDA launch-timeout interruption at a different position; resume complete epoch37, repeat incomplete epoch38. Preserve all native code, scientific settings and NAS retry. Underlying timeout cause remains unconfirmed; no automatic training restart loop.'}})
    appbind=previous['fields']['formal_run_application']['value'];assert sha(Path(appbind['path']))==appbind['sha256']
    app=json.loads(Path(appbind['path']).read_bytes())
    mine,=[r for r in app['runs'] if r['run_identity']=='cl829-mtr-womd-s20261006-a0013']
    mine.update(run_identity=IDENTITY,output_dir=str(ROOT/'runs'/IDENTITY),
        controlled_stop={'control_path':str(ROOT/'control/cl829-mtr-womd-s20261006/controlled_stop_a0014.json')})
    application=write('application_nas.json',app)
    documents={}
    for seed in (20261006,20261007,20261008):
        doc=json.loads((OLD/f'MTR_WOMD_S{seed}_NAS.json').read_bytes());f=doc['fields']
        f['formal_run_application']['value']=application
        if seed==20261006:
            for key in ('run_identity','output_dir','controlled_stop'):f[key]['value']=mine[key]
            f['parent_roots']['value']+=[{'root_id':'cl829-mtr-womd-s20261006-a0013','path':str(FAILED),'lineage_sha256':sha(FAILED/'RUN_LINEAGE.jsonl')}]
            if (FAILED/'verification_records.jsonl').is_file():
                f['verification_roots']['value'].append(binding(FAILED/'verification_records.jsonl'))
            doc['mtr']['restart']=restart
            doc['mtr']['mount_status_path']=str(ROOT/'control/cl829-mtr-womd-s20261006/mount_lost_a0014.json')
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
