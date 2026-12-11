"""Short-connection one-shot preparation control. Never restarts or signals a process."""
from pathlib import Path
import base64,hashlib,json,os,subprocess,sys,time
ROOT=Path(__file__).resolve().parent
def dump(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f);f.flush();os.fsync(f.fileno())
def load(p):return json.loads(p.read_bytes())
def process(pid):
    try:
        p=Path('/proc')/str(pid);raw=(p/'stat').read_text();parts=raw[raw.rfind(')')+2:].split()
        return dict(pid=pid,start_ticks=parts[19],state=parts[0],cmd=(p/'cmdline').read_bytes().decode('utf-8','replace'))
    except FileNotFoundError:return None
def launch(job,mode):
    folder=ROOT/('prepare_'+job)
    if mode=='N':
        from p14_common import approval
        approval(starting=True)
        if job!='N':raise ValueError('N identity mismatch')
    elif mode!='probe' or ROOT.name!='cl568_detached_probe_01' or job not in ('probe_ok','probe_fail'):raise ValueError('probe scope differs')
    folder.mkdir()  # exclusive one-shot claim; never remove/reuse/restart
    dump(folder/'intent.json',dict(job=job,mode=mode,at=time.time()))
    argv=[sys.executable,'-B',str(ROOT/'p14_detached_worker.py'),job,mode]
    try:
        with (folder/'runner.stdout.txt').open('xb') as out,(folder/'runner.stderr.txt').open('xb') as err,open(os.devnull,'rb') as inp:
            child=subprocess.Popen(argv,stdin=inp,stdout=out,stderr=err,start_new_session=True,close_fds=True)
        identity=process(child.pid);dump(folder/'launch.json',dict(pid=child.pid,process=identity,argv=argv,at=time.time()))
        return dict(state='launched',pid=child.pid,at=time.time())
    except BaseException as exc:dump(folder/'launch_error.json',dict(error=repr(exc),at=time.time()));raise
def poll(job):
    folder=ROOT/('prepare_'+job)
    if not folder.exists():return dict(state='failed',reason='no one-shot launch claim; no automatic launch retry')
    if (folder/'done.json').exists():return dict(state='completed',done=load(folder/'done.json'))
    if (folder/'exit.json').exists():
        status=load(folder/'exit.json')
        if status['rc']!=0:return dict(state='failed',exit=status)
    if (folder/'launch_error.json').exists():return dict(state='failed',error=load(folder/'launch_error.json'))
    identity=load(folder/'worker.json') if (folder/'worker.json').exists() else load(folder/'launch.json').get('process') if (folder/'launch.json').exists() else None
    if identity:
        current=process(identity['pid'])
        if current and current['start_ticks']==identity['start_ticks'] and current['state']!='Z' and str(ROOT/'p14_detached_worker.py') in current['cmd']:
            return dict(state='running',process=current)
        return dict(state='failed',reason='owned process absent and no completion marker',identity=identity)
    if time.time()-load(folder/'intent.json')['at']<30:return dict(state='running',reason='startup intent awaiting process identity')
    return dict(state='failed',reason='launch intent without process identity; no restart')
def fetch(job):
    folder=ROOT/('prepare_'+job);state=poll(job);files={}
    for name in ('result.json','done.json','exit.json','stdout.txt','stderr.txt','runner.stdout.txt','runner.stderr.txt','launch.json','worker.json'):
        p=folder/name
        if p.is_file():
            raw=p.read_bytes();files[name]=dict(sha256=hashlib.sha256(raw).hexdigest(),base64=base64.b64encode(raw).decode())
    return dict(state=state,files=files)
def main():
    op,job=sys.argv[1:3]
    if job not in ('N','probe_ok','probe_fail'):raise ValueError('invalid job')
    value=launch(job,sys.argv[3]) if op=='launch' else poll(job) if op=='poll' else fetch(job) if op=='fetch' else None
    if value is None:raise ValueError('invalid operation')
    print('P14_PREPARATION '+json.dumps(value),flush=True)
if __name__=='__main__':main()
