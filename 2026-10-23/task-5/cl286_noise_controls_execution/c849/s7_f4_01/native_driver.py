"""DRAFT native Windows driver. No launch until a separate exact approval is supplied."""
from pathlib import Path
import argparse,base64,copy,hashlib,io,json,os,shlex,shutil,subprocess,sys,tarfile,time,traceback
C=Path(__file__).resolve().parent;B=Path(r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution')
from f4_guard import install
install()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def save(p,v):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=True,indent=2)
def gate(path,starting=False):
    import datetime
    a=load(path);payload=C/'payload';plan=load(payload/'PLAN.json')
    assert plan['cases']==['F4a','F4b','F4c','F4d','F4e','F4old','F4main'] and a['training_watch']==load(payload/'RESOURCE_CONFIG.json')['training_watch']
    assert os.name=='nt' and a.get('approved') is True and a.get('synthetic_f4_authorized') is True and a.get('ruling_sha256')=='5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e'
    assert a['payload_manifest_sha256']==sha(payload/'PAYLOAD_MANIFEST.json') and a['uploader_sha256']==sha(C/'p14_upload_small_cl562.py')
    assert a['governing_sha256']=='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111'
    assert a['driver_sha256']==sha(Path(__file__))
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
    log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
    with log.open('xb') as f:f.write((C/'SYNTHETIC_BASELINE.md').read_bytes())
    save(root/'PREPARED.json',info)
    return root
def case_main(name,approval_path):
    a,plan=gate(approval_path,starting=True);root=Path(plan['local_roots'][name]);task=root/'task';code=task/'amendment04';rec=root/'records';rec.mkdir()
    info=load(root/'PREPARED.json');log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
    from cl822_scope import install_scope
    install_scope(rec);sys.path.insert(0,str(code));import cl286_controller as CT
    calls=[];snapshots=[];original=CT.ShortConnections.call;ack=CT.acknowledge_snapshot;cfg=load(code/'config.json')
    def call(self,argv,label):
        argv=list(argv)
        if label in ('launch','poll','reconcile','ack'):
            command=shlex.split(argv[-1]);assert command[2]==self.package+'/cl286_truth.py';command[2]=info['root']+'/p14_entry.py'
            argv[-1]=shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','CL286_P14_BUNDLE='+plan['remote_root'],'CL286_P14_APPROVAL_SHA='+sha(approval_path)]+command)
        calls.append(dict(label=label,argv=argv,at=time.time()));return original(self,argv,label)
    CT.ShortConnections.call=call
    def observed(snapshot,*args,**kwargs):
        snapshots.append(copy.deepcopy(snapshot));save(rec/('snapshot_%04d.json'%len(snapshots)),snapshot)
        value=copy.deepcopy(snapshot)
        save(rec/('ack_%04d.before.json'%len(snapshots)),dict(at=time.time(),snapshot=value,log_sha256=sha(log)))
        result=ack(value,*args,**kwargs)
        save(rec/('ack_%04d.after.json'%len(snapshots)),dict(at=time.time(),log_sha256=sha(log),last_number=CT.last_number(log.read_bytes())))
        if log.exists() and CT.last_number(log.read_bytes())==47 and not (rec/'through47.bin').exists():
            with (rec/'through47.bin').open('xb') as f:f.write(log.read_bytes())
        return result
    CT.acknowledge_snapshot=observed
    args=['--freeze-sha',info['freeze_sha256'],'--bindings-sha',info['bindings_sha256'],'--remote-bindings',info['bindings_path']];error=None
    save(rec/'native.before.json',dict(synthetic_baseline_sha256=sha(log),script_sha256=sha(__file__)))
    try:
        initial_number=CT.last_number(log.read_bytes())
        save(rec/'initial_copy.json',dict(number=initial_number,sha256=sha(log)))
        from f4_check import exercise
        save(rec/'checker_identities.json',{n:sha(C/n) for n in ('f4_check.py','f4_predicates.py')})
        exercise(sys.modules[__name__],CT,args,root,rec,log,initial_number,plan,approval_path,info)
    except BaseException as e:error=dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc());raise
    finally:
        save(rec/'native.after.json',dict(synthetic_log_sha256=sha(log),error=error,script_sha256=sha(__file__)));save(rec/'native_calls.json',calls)
def collect_case(plan,approval_path,info,rec):
    text=run_saved(ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/check_case.py')],'cl822_check',rec)
    result=parsed(text,'CL822_RESULT ')
    save(rec/'CL822_RESULT.json',result)
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);p.add_argument('--case',required=True,choices=('F4a','F4b','F4c','F4d','F4e','F4old'));args=p.parse_args()
    case_main(args.case,args.approval)
if __name__=='__main__':main()
