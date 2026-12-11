"""Windows session-independent request polling for the existing WOMD first-seed cross-root continuation."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
EXEC = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec')
WRAPPER = EXEC.parents[1] / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
RECEIVER = EXEC / 'pc_archive_one_241_formal.py'
CONTROL = '/home/thsxw/mtr_formal_241/control/cl829-mtr-womd-s20261006'
JOB = '/home/thsxw/mtr_formal_241/formal_training_resume_20261205/s20261006'
def now():
    return datetime.now(timezone.utc).isoformat()
def event(kind, **details):
    with (HERE/'receipt_service.jsonl').open('a',encoding='utf8') as f:
        print(json.dumps(dict(time=now(),pid=os.getpid(),event=kind,**details)),file=f,flush=True)
def main():
    if hashlib.sha256(WRAPPER.read_bytes()).hexdigest()!='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2' or hashlib.sha256(RECEIVER.read_bytes()).hexdigest()!='49ec0863ca23cf3382cf4f6dc8b9f7b5cad61a60c07eada5c86c34c523d2904c':
        raise RuntimeError('Bound wrapper or receiver changed')
    poll=HERE/'poll_a0004.sh'
    event('start')
    while True:
        cmd=[sys.executable,'-B',str(WRAPPER),'10.4.42.241','--script',str(poll),'--timeout','400']
        p=subprocess.run(cmd,capture_output=True)
        rows=p.stdout.decode('utf8','replace').splitlines()
        status=next((json.loads(x[8:]) for x in rows if x.startswith('SERVICE ')),None)
        if p.returncode or not any(x.endswith(' rc=0') for x in rows) or status is None:
            event('transport_error',result=rows[-2:])
            time.sleep(300)
            continue
        event('poll',**status)
        if status.get('terminal') is not None:
            if status['terminal']['rc'] or status['pending'] or status['ack_count']!=40:
                raise RuntimeError('Terminal or receipt history requires reconciliation')
            return
        for path,sha in status['pending']:
            if (EXEC/'records'/('pc_archive_one_'+sha)).exists():
                raise RuntimeError('Existing exclusive receiver attempt requires reconciliation: '+sha)
            event('receive',request=path,sha256=sha)
            with (HERE/('receive_'+sha+'.log')).open('xb') as out:
                result=subprocess.run([sys.executable,'-B',str(RECEIVER),path,sha],stdout=out,stderr=subprocess.STDOUT)
            if result.returncode:
                raise RuntimeError('Preserve receiver record for '+sha)
            event('ack',request=path,sha256=sha)
if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        event('requires_attention',error=repr(exc))
        raise
