"""DRAFT native Windows driver. No launch until a separate exact approval is supplied."""
from pathlib import Path
import argparse,base64,copy,hashlib,io,json,os,shlex,shutil,subprocess,sys,tarfile,time,traceback
C=Path(__file__).resolve().parent;B=C.parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def save(p,v):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=True,indent=2)
def gate(path,starting=False):
    import datetime
    a=load(path);payload=C/'p14_small_payload_cl562';plan=load(payload/'PLAN.json')
    assert plan['cases']==['F1','F2'] and a['training_watch']==load(payload/'production_config.json')['training_watch']
    assert os.name=='nt' and a.get('approved') is True and a.get('small_fixture_during_cl308_authorized') is True and a.get('ruling_sha256')=='48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b'
    assert a['payload_manifest_sha256']==sha(payload/'PAYLOAD_MANIFEST.json') and a['uploader_sha256']==sha(C/'p14_upload_small_cl562.py')
    assert a['driver_sha256']==sha(Path(__file__))
    assert a['lock_holder_sha256']==sha(C/'p14_lock_small_cl562.py')
    for rel,value in load(payload/'PAYLOAD_MANIFEST.json').items():assert sha(payload/rel)==value,rel
    if starting:
        now=datetime.datetime.now(datetime.timezone.utc);assert datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc'])
    if (C/'STOP_AFTER_CURRENT').exists():raise RuntimeError('STOP_AFTER_CURRENT set')
    assert shutil.disk_usage(B).free>=80000000000
    return a,plan
def ssh_argv(plan):return [plan['desktop_ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',plan['target']]
def remote_command(plan,a,path,args=()):
    return shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','CL286_P14_BUNDLE='+plan['remote_root'],'CL286_P14_APPROVAL_SHA='+a,plan['server_python'],'-B',path]+list(args))
def run_saved(argv,label,records,input_bytes=None):
    records.mkdir(parents=True,exist_ok=True);save(records/(label+'.before.json'),dict(argv=argv,at=time.time(),driver_sha256=sha(__file__)))
    with (records/(label+'.stdout.txt')).open('xb') as out,(records/(label+'.stderr.txt')).open('xb') as err:
        p=subprocess.run(argv,input=input_bytes,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
    save(records/(label+'.after.json'),dict(rc=p.returncode,at=time.time(),driver_sha256=sha(__file__)))
    if p.returncode:raise RuntimeError(label+' rc='+str(p.returncode)+'; stop, no retry')
    return (records/(label+'.stdout.txt')).read_text(encoding='utf-8')
def parsed(text,prefix):
    rows=[json.loads(x[len(prefix):]) for x in text.splitlines() if x.startswith(prefix)];assert len(rows)==1;return rows[0]
def local_case(info,plan,approval):
    root=Path(plan['local_roots'][info['case']]);assert not root.exists();root.mkdir();task=root/'task';task.mkdir()
    data=base64.b64decode(info['archive_base64']);assert hashlib.sha256(data).hexdigest()==info['archive_sha256']
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as tar:
        assert {m.name for m in tar.getmembers()}==set(info['members'])
        for m in tar.getmembers():
            dest=task/m.name;assert m.isfile() and dest.resolve().is_relative_to(task.resolve());raw=tar.extractfile(m).read();assert hashlib.sha256(raw).hexdigest()==info['members'][m.name]
            dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as f:f.write(raw)
    formal=Path(plan['formal_log']);log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
    with log.open('xb') as f:f.write(formal.read_bytes())
    save(root/'PREPARED.json',info)
    return root
def case_main(name,approval_path):
    a,plan=gate(approval_path,starting=True);root=Path(plan['local_roots'][name]);task=root/'task';code=task/'amendment04';rec=root/'records';rec.mkdir()
    info=load(root/'PREPARED.json');formal=Path(plan['formal_log']);log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';before=sha(formal)
    def guard(event,args):
        if event=='open' and args and isinstance(args[0],(str,bytes)):
            if os.path.normcase(os.fsdecode(args[0]))==os.path.normcase(os.devnull):return
            p=Path(os.fsdecode(args[0]))
            if p.suffix.lower() in ('.h5','.hdf5'):raise AssertionError('HDF5 forbidden')
            if p.resolve()==formal.resolve() and args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise AssertionError('formal log write forbidden')
    sys.addaudithook(guard);from cl822_scope import install_scope;install_scope(rec);sys.path.insert(0,str(code));import cl286_controller as CT
    calls=[];snapshots=[];original=CT.ShortConnections.call;ack=CT.acknowledge_snapshot;cfg=load(code/'config.json')
    def call(self,argv,label):
        argv=list(argv)
        if label in ('launch','poll','reconcile','ack'):
            command=shlex.split(argv[-1]);assert command[2]==self.package+'/cl286_truth.py';command[2]=info['root']+'/p14_entry.py'
            argv[-1]=shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','CL286_P14_BUNDLE='+plan['remote_root'],'CL286_P14_APPROVAL_SHA='+sha(approval_path)]+command)
        calls.append(dict(label=label,argv=argv,at=time.time()));return original(self,argv,label)
    CT.ShortConnections.call=call
    withholding=False
    def observed(snapshot,*args,**kwargs):
        snapshots.append(copy.deepcopy(snapshot));save(rec/('snapshot_%04d.json'%len(snapshots)),snapshot)
        value=copy.deepcopy(snapshot)
        if withholding:value['receipts']=[r for r in value['receipts'] if r['receipt']['sequence']<5]
        result=ack(value,*args,**kwargs)
        if log.exists() and CT.last_number(log.read_bytes())==47 and not (rec/'through47.bin').exists():
            with (rec/'through47.bin').open('xb') as f:f.write(log.read_bytes())
        return result
    CT.acknowledge_snapshot=observed
    args=['--freeze-sha',info['freeze_sha256'],'--bindings-sha',info['bindings_sha256'],'--remote-bindings',info['bindings_path']];error=None
    save(rec/'native.before.json',dict(formal_sha256=before,script_sha256=sha(__file__)))
    try:
        initial_number=CT.last_number(log.read_bytes())
        save(rec/'initial_copy.json',dict(number=initial_number,sha256=sha(log)))
        first=CT.main(args)
        if name=='F2':
            check_failed_case(CT, args, task, rec, first, log, initial_number, plan, approval_path, info)
            return
        assert first==0;final=load(task/'truth_run_01/remote_final_status.json')
        assert final['terminal']['status']=='completed' and len(final['receipts'])==15
        assert CT.last_number(log.read_bytes())==initial_number+15 and [r['ack']['acknowledgement']['number'] for r in final['receipts']]==list(range(initial_number+1,initial_number+16))
        assert load(task/'truth_run_01/publication.json')['appended'] is True
        assert (task/'REPORT_CL286.md').read_bytes().count(b'<!-- CL286 amendment04 report ')==1
        result=parsed(run_saved(ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/p14_compare.py')],'compare',rec),'P14_COMPARISON ')
        lines=log.read_text(encoding='utf-8').splitlines();products=[]
        for role in ('A1','A2','A3'):
            receipt=next(r['receipt']['payload'] for r in final['receipts'] if r['receipt']['role']==role)
            target=next(line for line in CT.receipt_text(receipt).splitlines() if line.startswith('\u4ea7\u7269\uff1a'))
            matches=[dict(line_number=i+1,text=line) for i,line in enumerate(lines) if line==target];assert len(matches)==1
            expected='\u9010\u6b21\u6536\u76ca\u6587\u4ef6\uff1a' if name=='F2' and role in ('A2','A3') else '\u672a\u5199\u6210\uff1b\u539f\u56e0\uff1a'
            assert expected in target
            if name=='F2' and role in ('A2','A3'):
                raw=receipt['raw_gains'];assert all(str(raw[k]) in target for k in ('path','bytes','sha256'))
            products.append(dict(role=role,source=str(log),expected=expected,observed=matches[0]))
        save(rec/'RECEIPT_TEXT_LINES.json',products)
        if name=='F2':
            missing=copy.deepcopy(final['receipts'][0]['receipt']['payload']);del missing['raw_gains']
            rendered=CT.receipt_text(missing);line=next(x for x in rendered.splitlines() if x.startswith('\u4ea7\u7269\uff1a'))
            expected='\u672a\u5c1d\u8bd5\uff08\u89d2\u8272\u672a\u5b8c\u6210\u6216\u7ea6\u7b80\u7ed3\u679c\u672a\u843d\u76d8\uff09';assert expected in line
            save(rec/'RECEIPT_MISSING_RAW_PURE.json',dict(source='F2 A1 retained payload, raw_gains key removed',candidate_sha256=sha(code/'cl286_controller.py'),observed=line,expected=expected,pure_function_calls=1,ssh_calls=0))
        assert result['passed']
        extra=collect_case(plan,approval_path,info,rec)
        assert extra['status']=='completed' and extra['compared']==15
        receipt=final['receipts'][0]['receipt']['payload']
        assert receipt['status']=='completed' and receipt['child_exitcode']==1
        assert CT.receipt_text(receipt) in log.read_text(encoding='utf-8')
        save(rec/'NATIVE_RESULT.json',dict(passed=True,case=name,result=result,formal_unchanged=sha(formal)==before))
    except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
    finally:
        save(rec/'native.after.json',dict(formal_sha256=sha(formal),error=error,script_sha256=sha(__file__)));save(rec/'native_calls.json',calls)
def collect_case(plan,approval_path,info,rec):
    text=run_saved(ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/check_case.py')],'cl822_check',rec)
    result=parsed(text,'CL822_RESULT ')
    save(rec/'CL822_RESULT.json',result)
    return result

def check_failed_case(CT,args,task,rec,first,log,initial_number,plan,approval_path,info):
    final=load(task/'truth_run_01/remote_final_status.json')
    envelopes=final['receipts']
    assert first!=0 and len(envelopes)==1
    item=envelopes[0]['receipt'];payload=item['payload']
    assert item['role']=='A1' and payload['status']=='stopped' and payload['child_exitcode']==1
    assert CT.receipt_text(payload) in log.read_text(encoding='utf-8')
    assert CT.last_number(log.read_bytes())==initial_number+1
    assert not (task/'truth_run_01/publication.json').exists()
    try:
        CT.main(args+['--continue','truth_run_01'])
    except ValueError as exc:
        message=str(exc)
        assert 'remote launch failed:' in message
        assert any(marker in message for marker in ('incomplete logged role cannot continue','completed/failed run cannot continue','every attempted role must be completed and reconciled before continuation'))
    else:
        raise AssertionError('continuation returned without expected rejection')
    result=collect_case(plan,approval_path,info,rec)
    assert result['status']=='stopped' and result['spawns']==['A1']
    assert CT.last_number(log.read_bytes())==initial_number+1
    save(rec/'NATIVE_RESULT.json',dict(passed=True,case='F2',observed_controller_rc=first,expected='nonzero; stopped A1 acknowledged once; continuation refused and no second spawn',continuation_error=message,result=result))

def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);p.add_argument('--case',choices=('F1','F2'));args=p.parse_args();a,plan=gate(args.approval,starting=True)
    if args.case:return case_main(args.case,args.approval)
    rec=C/'small_run_records';assert not rec.exists();rec.mkdir()
    # First SSH command is the required status query; no upload/launch precedes it.
    run_saved(ssh_argv(plan)+['nvidia-smi'],'00_nvidia_smi',rec)
    gate(args.approval,starting=True)
    upload_command=remote_command(plan,sha(args.approval),'-',[base64.b64encode(Path(args.approval).read_bytes()).decode()])
    run_saved(ssh_argv(plan)+[upload_command],'01_upload',rec,(C/'p14_upload_small_cl562.py').read_bytes())
    gate(args.approval,starting=True)
    text=run_saved(ssh_argv(plan)+[remote_command(plan,sha(args.approval),plan['remote_root']+'/p14_prepare_remote.py')],'02_prepare',rec)
    infos=[json.loads(line[len('P14_PREPARED '):]) for line in text.splitlines() if line.startswith('P14_PREPARED ')];assert [i['case'] for i in infos]==['F1','F2']
    for info in infos:
        gate(args.approval,starting=True);local_case(info,plan,a)
        run_saved([sys.executable,'-B',str(Path(__file__)),'--approval',str(Path(args.approval).resolve()),'--case',info['case']],info['case'],rec)
    save(rec/'P14_ALL_RESULT.json',dict(passed=True,cases=['F1','F2'],production_release=False,formal_truth=False))
if __name__=='__main__':main()
