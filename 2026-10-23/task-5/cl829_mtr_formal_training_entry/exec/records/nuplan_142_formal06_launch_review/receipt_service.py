"""Windows session-independent request polling for one released nuPlan attempt."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
EXEC = HERE.parents[1]
WRAPPER = EXEC.parents[1] / 'cl471_wayformer_training/remote/ssh142.py'
RECEIVER = EXEC / 'pc_archive_one.py'
CONTROL = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006'
JOB = CONTROL + '/runner-cl829-mtr-nuplan-s20261006-a0001'
def now():
    return datetime.now(timezone.utc).isoformat()
def event(kind, **details):
    with (HERE/'receipt_service.jsonl').open('a',encoding='utf8') as f:
        print(json.dumps(dict(time=now(),pid=os.getpid(),event=kind,**details)),file=f,flush=True)
def main():
    if hashlib.sha256(WRAPPER.read_bytes()).hexdigest()!='03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d' or hashlib.sha256(RECEIVER.read_bytes()).hexdigest()!='295d1f9befccf5aef1abf0d59523e62965407cdda4b0e4040b02c979b61026f2':
        raise RuntimeError('Bound wrapper or receiver changed')
    poll=HERE/'poll_06.sh'
    event('start')
    while True:
        cmd=[sys.executable,'-B',str(WRAPPER),'10.2.15.142','--script',str(poll),'--timeout','100']
        p=subprocess.run(cmd,capture_output=True)
        rows=p.stdout.decode('utf8','replace').splitlines()
        status=next((json.loads(x[8:]) for x in rows if x.startswith('SERVICE ')),None)
        if p.returncode or not any(x.endswith(' rc=0') for x in rows) or status is None:
            event('transport_error',result=rows[-2:])
            time.sleep(5)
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
