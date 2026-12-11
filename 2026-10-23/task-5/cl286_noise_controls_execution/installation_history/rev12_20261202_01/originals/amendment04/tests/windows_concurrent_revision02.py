# -*- coding: utf-8 -*-
"""Native writer killed inside append, followed by simultaneous recovery and appenders."""
import test_support as TS
import base64
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import cl286_controller as CT
root=Path(sys.argv[1]).resolve();assert root.is_relative_to((TS.TASK/'amendment04_work').resolve())
task=root/'task';log=root/'external'/'synthetic.md'
CT.__file__=str(task/'amendment04/cl286_controller.py')
def receipt(role):return dict(role=role,seed='synthetic',freeze_sha256='f'*64,opens=1,closes=1,status='completed')
if len(sys.argv)>2:
    mode=sys.argv[2]
    if mode=='crash':
        original=os.fdopen
        class TornWriter:
            def __init__(self,stream):self.stream=stream
            def __enter__(self):return self
            def __exit__(self,*args):return self.stream.__exit__(*args)
            def __getattr__(self,name):return getattr(self.stream,name)
            def write(self,data):
                cut=data.index('第'.encode())+1
                self.stream.write(data[:cut]);self.stream.flush();os.fsync(self.stream.fileno())
                os._exit(79)
        os.fdopen=lambda *a,**k:TornWriter(original(*a,**k))
        CT.append_receipt(log,receipt('A1'),True)
        raise AssertionError('crash not reached')
    ack=CT.append_receipt(log,receipt(mode),True)
    (task/(str(os.getpid())+'.ack.json')).write_bytes(json.dumps(ack).encode())
    raise SystemExit(0)
root.mkdir(parents=True,exist_ok=False);task.mkdir();log.parent.mkdir();prefix='## 第 4 条（本机合成）\n'.encode();log.write_bytes(prefix)
checks=[]
def eq(name,a,b):
    checks.append(dict(case='revision02 Windows simultaneous recovery',name=name,actual=a,expected=b,ok=a==b));assert a==b,name
p=subprocess.run([sys.executable,'-B',__file__,str(root),'crash'],capture_output=True)
eq('writer dies inside original append with native lock',p.returncode,79)
torn=log.read_bytes();record=CT.pending_directory(log)/'000005.json';pending=CT.load(record);entry=base64.b64decode(pending['entry_base64'])
eq('write reached torn UTF8 after durable pending publication',torn,prefix+entry[:entry.index('第'.encode())+1])
eq('pending placed in task',record.resolve().is_relative_to(task.resolve()),True)
before=hashlib.sha256(record.read_bytes()).hexdigest()
children=[subprocess.Popen([sys.executable,'-B',__file__,str(root),'A1' if i%2==0 else 'A2'],stdout=subprocess.PIPE,stderr=subprocess.PIPE) for i in range(8)]
outputs=[p.communicate(timeout=90) for p in children]
eq('eight concurrent recovering writers succeed',[p.returncode for p in children],[0]*8)
acks=[json.loads(p.read_bytes()) for p in task.glob('*.ack.json')]
eq('all concurrent writers acknowledged',len(acks),8)
for role,number in [('A1',5),('A2',6)]:
    same=[r for r in acks if r['role']==role]
    eq(role+' concurrent acknowledgements exact',[len(same),all(r==same[0] for r in same),same[0]['number']],[4,True,number])
    key=('\nCL286-amendment04/'+'f'*64+'/'+role+'\n').encode()
    eq(role+' one authoritative entry',log.read_bytes().count(key),1)
eq('torn prefix only extended',log.read_bytes().startswith(torn),True)
eq('recovered exact committed entry',log.read_bytes().startswith(prefix+entry),True)
eq('pending original bytes retained',hashlib.sha256(record.read_bytes()).hexdigest(),before)
eq('concurrent recovery sequence exact',CT.last_number(log.read_bytes()),6)
eq('outside task no new siblings',[p.name for p in log.parent.iterdir()],['synthetic.md'])
(root/'children.stderr.json').write_bytes(json.dumps([err.decode('utf-8','replace') for out,err in outputs]).encode())
(root/'results.json').write_bytes((json.dumps(dict(passed=True,checks=checks,exceptions=[]),ensure_ascii=False,indent=2,default=lambda b:hashlib.sha256(b).hexdigest())+'\n').encode())
print(len(checks),'native simultaneous recovery assertions passed')
