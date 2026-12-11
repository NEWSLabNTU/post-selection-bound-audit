"""CL v0.50 step B: close the two d49 test HELDs via the live d49 test scheduler, then SIGTERM it once."""
import json,subprocess,time
from pathlib import Path
from preflight_readonly import SSH,PY
HERE=Path(__file__).resolve().parent;OUT=HERE/'cleanup'
REMOTE=r'''
import hashlib,json,os,signal,subprocess,sys,time,traceback
from pathlib import Path
D49=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d49_mem_a1');R=str(D49/'compatibility')+'/'
SERVICE={'pid':2322945,'start_ticks':637478986,'session_id':2322945,'process_group_id':2322945}
GONE=[(2322947,637479103,'writer'),(2322946,637479086,'controller')]
HELD=[{'token':'93830df983bb407f8311a6e1a1bfb559','expected_task_id':'d49-compatibility-runtime','expected_output_root':R+'runtime','reserved':67702784,'actual':20480},
      {'token':'dd5ca3e72db44cd6b5bdbf55a375a429','expected_task_id':'d49-compatibility-publish','expected_output_root':R+'reports','reserved':33820672,'actual':8192}]
log={'steps':[],'signal_sent':False,'stopped':None}
def step(name,inp,out):log['steps'].append({'step':name,'time_ns':time.time_ns(),'input':inp,'output':out})
def ident(pid):
    try:raw=Path('/proc/%d/stat'%pid).read_text()
    except FileNotFoundError:return None
    f=raw[raw.rfind(')')+2:].split()
    return {'pid':pid,'state':f[0],'start_ticks':int(f[19]),'session_id':int(f[3]),'process_group_id':int(f[2]),'parent_pid':int(f[1])}
def immutable_ok():
    cur=ident(SERVICE['pid'])
    ok=cur is not None and all(cur[k]==v for k,v in SERVICE.items())
    return ok,cur
def unsettled(st):return sorted((r['token'],r['task_id'],r['output_root'],r['reserved_bytes'],r['actual_written_bytes'],r['state']) for r in st['reservations'] if r['state'] in ('ACTIVE','HELD'))
try:
    gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True).stdout;step('1_nvidia_smi',None,gpu)
    ok,cur=immutable_ok();gone={n:ident(p) for p,t,n in GONE}
    exited={n:(gone[n] is None or gone[n]['start_ticks']!=t) for p,t,n in GONE}
    step('2_identity',{'expected_immutable':SERVICE,'writer_controller':GONE},{'service':cur,'immutable_match':ok,'parent_pid_recorded_only':cur and cur['parent_pid'],'others':gone,'exited':exited})
    if not ok or not all(exited.values()):raise SystemExit('STOP_IDENTITY')
    C=D49/'pkg/C'
    assert hashlib.sha256((C/'ledger_client.py').read_bytes()).hexdigest()=='b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805'
    sys.path.insert(0,str(C));from ledger_client import LedgerClient
    client=LedgerClient({'kind':'unix','path':str(D49/'s')})
    st=client.status();step('3_status_before',{'endpoint':str(D49/'s')},st)
    if unsettled(st)!=sorted((h['token'],h['expected_task_id'],h['expected_output_root'],h['reserved'],h['actual'],'HELD') for h in HELD):raise SystemExit('STOP_STATUS_MISMATCH')
    for h in HELD:
        args={'token':h['token'],'expected_task_id':h['expected_task_id'],'expected_output_root':h['expected_output_root'],'worker_pid':2322947,'worker_start_ticks':637479103}
        try:res=client.close_held(**args)
        except Exception as exc:
            step('4_close_held',args,{'rejected':True,'error':repr(exc)});raise SystemExit('STOP_CLOSE_REJECTED')
        step('4_close_held',args,res)
        if res.get('state')!='CLOSED_RESIDUAL' or res.get('files_modified_or_deleted') is not False:raise SystemExit('STOP_CLOSE_UNEXPECTED')
    st=client.status();step('5_status_after',None,st)
    if unsettled(st):raise SystemExit('STOP_UNSETTLED_REMAIN')
    ok,cur=immutable_ok();step('6_identity_before_signal',SERVICE,{'service':cur,'immutable_match':ok})
    if not ok:raise SystemExit('STOP_IDENTITY_BEFORE_SIGNAL')
    os.kill(SERVICE['pid'],signal.SIGTERM);log['signal_sent']=True;sent=time.time_ns()
    step('6_sigterm',{'pid':SERVICE['pid'],'signal':'SIGTERM'},{'sent_ns':sent})
    polls=[];exited=False;deadline=time.monotonic()+10
    while time.monotonic()<deadline:
        cur=ident(SERVICE['pid']);polls.append({'t_ns':time.time_ns(),'stat':cur})
        if cur is None or cur['start_ticks']!=SERVICE['start_ticks']:exited=True;break
        time.sleep(.25)
    sock=D49/'s'
    step('7_poll',{'max_seconds':10},{'exited':exited,'polls':polls[-5:],'poll_count':len(polls),
        'socket_exists':sock.exists() or sock.is_symlink(),'socket_deleted_by_us':False})
    log['stopped']='COMPLETED'
except SystemExit as exc:log['stopped']=str(exc)
except BaseException as exc:log['stopped']='ERROR';log['error']=traceback.format_exc()
print(json.dumps(log))
'''
def main():
    OUT.mkdir(exist_ok=False)
    (OUT/'REMOTE_SCRIPT.py').write_text(REMOTE,encoding='utf-8')
    cp=subprocess.run(SSH+[PY+' -B -'],input=REMOTE.encode(),capture_output=True,timeout=120)
    (OUT/'SSH.stdout').write_bytes(cp.stdout);(OUT/'SSH.stderr').write_bytes(cp.stderr)
    if cp.returncode:print(cp.stderr.decode(errors='replace'));raise SystemExit(cp.returncode)
    d=json.loads(cp.stdout)
    (OUT/'CLEANUP.json').write_text(json.dumps(d,indent=2),encoding='utf-8')
    print(json.dumps({'stopped':d['stopped'],'signal_sent':d['signal_sent'],'steps':[s['step'] for s in d['steps']]}))
    raise SystemExit(0 if d['stopped']=='COMPLETED' else 2)
if __name__=='__main__':main()
