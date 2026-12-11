"""Shared by N driver and authorized probe; never repeats launch."""
from pathlib import Path
import base64,hashlib,json,subprocess,time,os
from p14_retry import run_retry,save
class PreparationFailed(RuntimeError):pass
def parsed(text):
    rows=[json.loads(line[len('P14_PREPARATION '):]) for line in text.splitlines() if line.startswith('P14_PREPARATION ')];assert len(rows)==1;return rows[0]
def run_detached(command,job,mode,records,interval=60,max_attempts=10,poll_seconds=30,on_state=None):
    records=Path(records);records.mkdir(parents=True,exist_ok=True)
    argv=command('launch',job,mode);save(records/'launch.before.json',dict(argv=argv,at=time.time()));rc=None
    with (records/'launch.stdout.txt').open('xb') as out,(records/'launch.stderr.txt').open('xb') as err:
        p=subprocess.run(argv,stdout=out,stderr=err,timeout=180,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0);rc=p.returncode
    save(records/'launch.after.json',dict(rc=rc,at=time.time()))
    if rc not in (0,255):raise PreparationFailed('launch rc='+str(rc))
    # An uncertain launch (255) is only reconciled by polling, never replayed.
    for index in range(1,100001):
        state=parsed(run_retry(command('poll',job), 'poll_%06d'%index,records,interval,max_attempts))
        if on_state:on_state(state)
        if state['state'] in ('completed','failed'):
            fetched=parsed(run_retry(command('fetch',job),'fetch',records,interval,max_attempts))
            for name,item in fetched['files'].items():
                raw=base64.b64decode(item['base64']);assert hashlib.sha256(raw).hexdigest()==item['sha256']
                with (records/name).open('xb') as f:f.write(raw)
            if state['state']=='failed':raise PreparationFailed(json.dumps(state))
            raw=(records/'result.json').read_bytes();assert hashlib.sha256(raw).hexdigest()==state['done']['result_sha256']
            return json.loads(raw)['infos']
        if state['state']!='running':raise PreparationFailed('unknown preparation state')
        time.sleep(poll_seconds)
    raise PreparationFailed('poll count limit reached; remote left untouched')
