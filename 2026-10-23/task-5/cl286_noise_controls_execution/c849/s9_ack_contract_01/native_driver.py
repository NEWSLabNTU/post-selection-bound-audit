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
S7=C.parent/'s7_f4_01'
from driver_contract import authority,read_prior,current_equals_prior,row,need,OLD,S8

def gate(path,starting=False):
    import datetime
    if Path(path).resolve()!=S7/'APPROVAL.json':raise ValueError('remote approval path')
    a=authority(Path(os.environ['CL849_FUTURE_AUTH']),os.environ['CL849_FUTURE_AUTH_SHA'],C/'LOCAL_CONTINUATION_S9.json',datetime.datetime.now(datetime.timezone.utc))
    plan=load(S8/'PLAN.json')
    original=load(S7/'PLAN.json');original['local_roots']['F4a']=str(OLD)
    need(original==plan,'original case mappings')
    need(os.name=='nt' and shutil.disk_usage(B).free>=80000000000,'desktop prerequisites')
    need(not (C/'STOP_AFTER_CURRENT').exists(),'operator stop')
    return a,plan

def check_fresh():
    r=C/'future_ssh_records'
    need(load(r/'01_current_readback.after.json')['rc']==0,'fresh probe return')
    p=r/'01_current_readback.stdout.txt'
    need(p.read_text(encoding='utf8').rstrip().endswith('S9_FRESH_PRECONDITIONS_PASS'),'fresh probe incomplete')
    current_equals_prior(read_prior()['witness'],row(p,'F4_WITNESS '))

def prepared_records():
    text=(S7/'ssh_records_retry_01/03_prepare_once.stdout.txt').read_text(encoding='utf-8')
    return [json.loads(line[len('P14_PREPARED '):]) for line in text.splitlines() if line.startswith('P14_PREPARED ')]
def verify_archive(info):
    data=base64.b64decode(info['archive_base64'],validate=True)
    if hashlib.sha256(data).hexdigest()!=info['archive_sha256']:raise ValueError('archive identity')
    result={}
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as tar:
        for member in tar.getmembers():
            name=member.name
            if not member.isfile() or Path(name).is_absolute() or '..' in Path(name).parts or name in result:raise ValueError('archive member path')
            raw=tar.extractfile(member).read()
            if hashlib.sha256(raw).hexdigest()!=info['members'].get(name):raise ValueError('archive member identity')
            result[name]=raw
    if set(result)!=set(info['members']):raise ValueError('archive member set')
    return result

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
    files=verify_archive(info)
    root=Path(plan['local_roots'][info['case']])
    if root.exists():raise ValueError('local root occupied')
    root.mkdir();task=root/'task';task.mkdir()
    for name,raw in files.items():
        dest=task/name
        if not dest.resolve().is_relative_to(task.resolve()):raise ValueError('archive destination')
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as f:f.write(raw)
    log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
    with log.open('xb') as f:f.write((S8/'SYNTHETIC_BASELINE.md').read_bytes())
    save(root/'PREPARED.json',info)
    return root

def case_main(name,approval_path):
    a,plan=gate(approval_path,starting=True);root=Path(plan['local_roots'][name]);task=root/'task';code=task/'amendment04';rec=C/'future_records'/name;rec.mkdir(parents=True,exist_ok=False);check_fresh()
    info=load(root/'PREPARED.json');log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
    from cl822_scope import install_scope
    install_scope(rec);sys.path.insert(0,str(code));import cl286_controller as CT
    calls=[];snapshots=[];original=CT.ShortConnections.call;ack=CT.acknowledge_snapshot;cfg=load(code/'config.json')
    original_main=CT.main
    def timed_main(*args,**kwargs):
        gate(approval_path,starting=True)
        if name=='F4a':
            need(len(args)==1 and args[0][-2:]==['--continue','truth_run_01'],'initial restart or wrong F4a generation')
        return original_main(*args,**kwargs)
    CT.main=timed_main

    def call(self,argv,label):
        argv=list(argv)
        if label=='launch':
            gate(approval_path,starting=True)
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
        if name=='F4a':
            need(log.read_bytes()==(OLD/'records/synthetic_log_g1.md').read_bytes(),'occupied journal differs')
            initial_number=read_prior()['initial']
        save(rec/'initial_copy.json',dict(number=initial_number,sha256=sha(S8/'SYNTHETIC_BASELINE.md'),adopted_log_sha256=sha(log)))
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
