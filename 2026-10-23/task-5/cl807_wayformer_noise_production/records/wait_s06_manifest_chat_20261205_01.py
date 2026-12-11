"""Foreground chat-side waiting only; each target request is read-only and bounded."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys,time

root=Path(__file__).resolve().parents[2]
reader=Path(__file__).with_name('read_s06_manifest_wait_status_142.sh')
wrapper=root/'cl471_wayformer_training/remote/ssh142.py'
log=Path(__file__).with_name('WAIT_S06_MANIFEST_CHAT_20261205_01_RAW.txt')
with log.open('x',encoding='utf-8') as out:
    while True:
        p=subprocess.run([sys.executable,str(wrapper),'10.2.15.142','--script',str(reader),'--timeout','45'],cwd=root,capture_output=True,encoding='utf-8',errors='replace')
        out.write(p.stdout);out.write(p.stderr);out.flush()
        rows=[s for s in p.stdout.splitlines() if s.startswith('CL807_S06_MANIFEST_WAIT_STATUS ')]
        ssh=[s for s in p.stdout.splitlines() if s.startswith('[ssh_log]')]
        if p.returncode!=0 or len(rows)!=1 or not ssh or 'rc=0' not in ssh[-1]:
            print('CL807_LOCAL_WAIT_READ_ERROR',p.stdout,p.stderr,flush=True);sys.exit(2)
        r=json.loads(rows[0].split(' ',1)[1]);print(rows[0],ssh[-1],flush=True)
        if r['total_exit_code'] is not None or r['manifest_exit_code'] not in (None,0) or not r['launcher_alive']:
            print('CL807_LOCAL_WAIT_END',json.dumps(r,sort_keys=True),flush=True);break
        time.sleep(30)
