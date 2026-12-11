"""Reconnect to unchanged r1 one-shot server controls; no new detach mechanism."""
from pathlib import Path
import base64,hashlib,json,subprocess,time,uuid,os
from p14_retry import run_retry
from p14_resume_state import write_new,StopResume
def parse(text,prefix='P14_PREPARATION '):
    rows=[json.loads(s[len(prefix):]) for s in text.splitlines() if s.startswith(prefix)]
    if len(rows)!=1:raise StopResume('one response required: '+prefix)
    return rows[0]
def unique(root,label):
    p=Path(root)/(label+'_'+str(time.time_ns())+'_'+uuid.uuid4().hex);p.mkdir(parents=True);return p
def query(argv,root,label,prefix='P14_PREPARATION '):
    rec=unique(root,label);return parse(run_retry(argv,label,rec,60,10),prefix)
def launch_once(argv,root):
    # Remote Popen/start_new_session, identity, done/exit semantics are r1 bytes.
    rec=unique(root,'one_launch');write_new(rec/'before.json',dict(argv=argv,at=time.time()));rc=None;error=None
    try:
        with (rec/'stdout.txt').open('xb') as out,(rec/'stderr.txt').open('xb') as err:
            p=subprocess.run(argv,stdout=out,stderr=err,timeout=180,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0);rc=p.returncode
    except BaseException as exc:error=repr(exc);raise
    finally:write_new(rec/'after.json',dict(rc=rc,error=error,at=time.time()))
    if rc not in (0,255):raise StopResume('launch rc='+str(rc))
def collect(command,root):
    data=query(command('fetch'),root,'fetch');state=data['state']
    if state['state']!='completed':raise StopResume('not completed: '+str(state))
    rec=unique(root,'fetched');raws={}
    for name,item in data['files'].items():
        if name not in ('result.json','done.json','exit.json','stdout.txt','stderr.txt','runner.stdout.txt','runner.stderr.txt','launch.json','worker.json'):raise StopResume('unexpected fetched member')
        raw=base64.b64decode(item['base64'],validate=True)
        if hashlib.sha256(raw).hexdigest()!=item['sha256']:raise StopResume('fetch digest mismatch')
        with (rec/name).open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
        raws[name]=raw
    if hashlib.sha256(raws['result.json']).hexdigest()!=state['done']['result_sha256']:raise StopResume('result completion SHA mismatch')
    return json.loads(raws['result.json'])['infos'],rec
