"""Bounded 255-only retries. Every attempt has independent immutable records."""
from pathlib import Path
import json,os,subprocess,time
def save(p,v):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def run_retry(argv,label,records,interval=60,max_attempts=10,wait=time.sleep):
    records=Path(records);records.mkdir(parents=True,exist_ok=True)
    for attempt in range(1,max_attempts+1):
        stem=records/(label+'_attempt_%02d'%attempt);save(Path(str(stem)+'.before.json'),dict(argv=argv,at=time.time(),attempt=attempt))
        rc=None;error=None
        try:
            with Path(str(stem)+'.stdout.txt').open('xb') as out,Path(str(stem)+'.stderr.txt').open('xb') as err:
                p=subprocess.run(argv,stdout=out,stderr=err,timeout=180,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0);rc=p.returncode
        except BaseException as exc:error=repr(exc);raise
        finally:save(Path(str(stem)+'.after.json'),dict(rc=rc,error=error,at=time.time()))
        if rc==0:return Path(str(stem)+'.stdout.txt').read_text(encoding='utf-8')
        if rc!=255 or attempt==max_attempts:raise RuntimeError(label+' rc='+str(rc)+' attempt='+str(attempt)+'; stopped')
        wait(interval)
