"""Native Windows crashes and concurrent appenders, confined to a disposable journal."""
import test_support as TS
import base64
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import cl286_controller as CT

root=Path(sys.argv[1]).resolve()
assert root.is_relative_to((TS.TASK/'amendment04_work').resolve())
r=dict(role='A1',seed='synthetic',freeze_sha256='f'*64,opens=1,closes=1,status='completed')
if len(sys.argv)>2:
    log=root/'synthetic.md'
    if sys.argv[2]=='append':
        ack=CT.append_receipt(log,r,idempotent=True)
        (root/(str(os.getpid())+'.ack.json')).write_bytes(json.dumps(ack).encode())
    else:
        pending=json.loads((root/'synthetic.md.pending/000005.json').read_text(encoding='utf-8'))
        entry=base64.b64decode(pending['entry_base64'])
        with CT.exclusive_writer(log) as stream:
            stream.seek(0,2);stream.write(entry[:int(sys.argv[2])]);stream.flush();os.fsync(stream.fileno())
        os._exit(79)
    raise SystemExit(0)
root.mkdir(parents=True,exist_ok=False);checks=[]
def eq(name,actual,expected):
    checks.append(dict(case='revision01 Windows recovery',name=name,actual=actual,expected=expected,ok=actual==expected))
    assert actual==expected,name
prefix='## 第 4 条（本机合成）\n'.encode();stamp='2026-11-20T12:00:00+08:00'
entry=CT.receipt_entry(prefix,5,r,stamp)
key=b'CL286-amendment04/'+b'f'*64+b'/A1'
begin=entry.index(key)
cuts={0,len(entry),1,2,3,4,5,6,7,8,9,len(entry)-1}
cuts.update(i for i,c in enumerate(entry) if c==10)
cuts.update(range(begin,begin+len(key)+1))
cuts.update(i for i,c in enumerate(entry) if 0x80<=c<0xc0)
for cut in sorted(cuts):
    folder=root/str(cut);folder.mkdir();log=folder/'synthetic.md';log.write_bytes(prefix)
    pending=dict(original_length=len(prefix),original_sha256=hashlib.sha256(prefix).hexdigest(),number=5,local_time=stamp,
                 entry_base64=base64.b64encode(entry).decode(),entry_sha256=hashlib.sha256(entry).hexdigest())
    CT.durable_local_record(folder/'synthetic.md.pending/000005.json',pending)
    p=subprocess.run([sys.executable,'-B',__file__,str(folder),str(cut)],capture_output=True)
    ack=CT.append_receipt(log,r,idempotent=True)
    eq('native crash boundary '+str(cut),[p.returncode,log.read_bytes()==prefix+entry,ack['number']],[79,True,5])
folder=root/'concurrent';folder.mkdir();log=folder/'synthetic.md';log.write_bytes(prefix)
children=[subprocess.Popen([sys.executable,'-B',__file__,str(folder),'append'],stdout=subprocess.PIPE,stderr=subprocess.PIPE) for _ in range(8)]
out=[p.communicate(timeout=60) for p in children]
eq('eight native writers succeed',[p.returncode for p in children],[0]*8)
acks=[json.loads(p.read_text()) for p in folder.glob('*.ack.json')]
eq('all eight receive same exact acknowledgement',[len(acks),all(a==acks[0] for a in acks)],[8,True])
eq('concurrent duplicate has one entry',[CT.last_number(log.read_bytes()),log.read_bytes().count(b'\n'+key+b'\n')],[5,1])
eq('concurrent prefix retained',log.read_bytes().startswith(prefix),True)
(root/'results.json').write_bytes((json.dumps(dict(passed=True,checks=checks,exceptions=[]),ensure_ascii=False,indent=2)+'\n').encode())
print(len(checks),'native Windows recovery assertions passed')
