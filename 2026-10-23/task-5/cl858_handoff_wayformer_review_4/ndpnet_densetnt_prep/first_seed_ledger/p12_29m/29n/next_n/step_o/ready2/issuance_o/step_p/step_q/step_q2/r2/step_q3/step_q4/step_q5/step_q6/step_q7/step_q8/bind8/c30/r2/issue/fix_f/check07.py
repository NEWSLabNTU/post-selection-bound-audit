import types,time,json,subprocess
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
s=D/'custody07.py'
b=s.read_bytes()
assert sha256(b).hexdigest()=='5318757245fa614073ce815facba154a1f19d6ad1997e675a53d1d6894f6acb5'
c=types.ModuleType('test')
c.__file__=str(s)
exec(compile(b,str(s),'exec'),vars(c))
p,j,i=c.boot()
j.fresh(j.registered30(),time.time_ns())
bad=p.bridge()
path,pin,n=j._approved
assert n==12873
try:bad.bind07(path,pin,12882)
except ValueError:pass
else:raise AssertionError
ix=dict(cell='NDPNet',purpose='control-supervise',attempt=j.ATTEMPT,domain='P12_ND_29Q_AUDIT07',sequence=1)
p.index(ix)
try:p.index(dict(ix,attempt='P12_ND_29Q06'))
except ValueError:pass
else:raise AssertionError
print('registration bound. nonstatic frame and previous attempt denied')
src=p.original()[0].decode()
stub="""import json,resource
def data(x):return json.loads(x)
def unbox(x):return x
def run(v,x,y):
    global _phase
    _phase='supervise'
    assert resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss==0
    if v==1:raise ValueError('hidden')
    if v==2:raise type('hidden',(Exception,),{})('hidden')
    return True
""" +src[src.index("_phase='decode'\n"):]
p.original=lambda:(stub.encode(),{}, {})
for v,out in enumerate([b'true\n',b'ND07_FAIL supervise ValueError\n',b'ND07_FAIL supervise Other\n']):
    cmd=p.compose(v).decode().splitlines(True)
    assert cmd[0]=='nvidia-smi --help >/dev/null 2>&1 || exit $?\n'
    cmd[0]="/usr/bin/python3 -IB -c 'pass' || exit $?\n"
    cmd[4]='/usr/bin/python3 '+cmd[4][cmd[4].index('-IB -X'):]
    raw=''.join(cmd).encode()
    proc=subprocess.run(['wsl.exe','--distribution','Ubuntu-22.04','--cd','/','--exec','/bin/bash','--noprofile','--norc','-s'],input=raw,capture_output=True,timeout=45)
    assert proc.returncode==int(v>0) and proc.stdout==out and b'hidden' not in proc.stderr
    if v:
        def receipt(out):
            m=json.dumps(dict(n=1,host=p.HOST,start=1,end=2,request_sha256=p.h(raw),rc=1,stdout_sha256=p.h(out),stderr_sha256=p.h(b''))).encode()
            return p.verify(raw,{'meta.json':m,'index.jsonl':m,'request.txt':raw.replace(b'\n',b'\r\n'),'stdout.txt':out,'stderr.txt':b''},0)
        assert receipt(out)==out.decode().strip()
        try:receipt(out+b'hidden')
        except ValueError:pass
        else:raise AssertionError
print('separate child, zero previous child peak, true exits 0 and 1, safe exception and fallback, extra text denied')
