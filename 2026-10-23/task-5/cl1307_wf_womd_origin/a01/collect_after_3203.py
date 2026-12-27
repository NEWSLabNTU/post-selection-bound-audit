"""Read only retained administrative receipts and approved public stdout. No launch path."""
from pathlib import Path
import base64, hashlib, json, os, re, subprocess, sys, time

B = Path(__file__).resolve().parent
tool = B.parents[1] / 'cl471_wayformer_training/remote/ssh142.py'
def h(b):return hashlib.sha256(b).hexdigest()
def ensure(x):
    if not x:raise ValueError()
def put(n,b):
    with (B/n).open('xb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())

def receive():
    q=B/'collect.sh'
    ensure(h(q.read_bytes())==sys.argv[1])
    r=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(tool),'10.2.15.142',
                      '--script',str(q),'--timeout','90'],capture_output=True)
    m=re.search(rb'\[ssh_log\] #(\d+) host=10.2.15.142 rc=0',r.stdout[-150:])
    ensure(m and not r.returncode and not r.stderr)
    d=tool.parent/'ssh142_log'/(m[1].decode()+'_10.2.15.142')
    meta=json.loads((d/'meta.json').read_bytes())
    b=(d/'stdout.txt').read_bytes()
    ensure(meta['request_sha256']==sys.argv[1] and meta['stdout_sha256']==h(b) and meta['rc']==0)
    lines=b.decode().splitlines()
    ensure(lines[1]=='1a62529c97b8c84889ca9ae9d21c81bb82b2b9a3c6bafe7ea5aeada721b12547  WF-T-CL1307-a01.intent')
    put('receipt_'+m[1].decode()+'.json',(d/'meta.json').read_bytes())
    if lines[2]=='989273 dead=0 rc=':return False
    ensure(lines[2]=='989273 dead=1 rc=0' and lines[4]=='SUBMIT_PID 989278' and lines[5].startswith('RAW_EXIT 0 '))
    data=b''.join(base64.b64decode(s[7:],validate=True) for s in lines if s.startswith('PUBLIC '))
    ensure(lines[6]==f'PUBLIC_SHA256 {h(data)} {len(data)}' and lines[-3].startswith('OUTER_END '))
    admin=(lines[-1]+'\n').encode()
    ensure(lines[-2]==h(admin)+'  WF-T-CL1307-a01.administrative.json')
    a=json.loads(admin)
    v=json.loads(data)
    ensure(a['pid']==989278 and a['run']=='WF-T-CL1307-a01' and a['readback'] is False)
    ensure(a['manifest']=='002c3dea833534c5d8fba6f27f139d164ae19cd35a387f2eb816cbc5801d5dfe')
    ensure(a['owner_record']=='ce1fa2612da7d71aec23c53dd66a60a74e130cb6da9ff1d099d862122fc5da1c')
    ensure(set(v)=={'counts','v0','sha256'} and len(v['counts'])==100 and v['sha256']==a['artifact_sha256'])
    put('administrative.json',admin)
    put('public.json',data)
    put('terminal.json',json.dumps(dict(ssh=str(d),exit=lines[5],end=lines[-3],public=h(data),administrative=h(admin))).encode())
    return True

put('collector_after_3203.pid',str(os.getpid()).encode())
try:
    while not receive():time.sleep(120)
except BaseException:
    put('collection_after_3203.HOLD',b'REVIEW ORIGINAL RECEIPT. NO RETRY.\n')
    sys.exit(1)
