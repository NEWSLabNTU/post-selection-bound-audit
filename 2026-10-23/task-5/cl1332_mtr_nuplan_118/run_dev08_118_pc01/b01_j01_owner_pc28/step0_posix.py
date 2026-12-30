"""PC-only check of the correction order, both receipts and factual basis of the simulation change."""
import hashlib, re, traceback, sys, contextlib
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def receipt(r,h):
    lines=r.decode().splitlines()
    eq('receipt end',lines[-1],'RESULT: PASS')
    eq('receipt after fill',lines[1],'draft sha256 after fill: '+h)
def main():
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    rc=(T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_J01_PC_WINDOWS_TO_POSIX_AM28.txt').read_bytes()
    order=(T/'cl_mainline_coord_resume_20261226/takeover/J01_PC_WINDOWS_TO_POSIX_AM28.md').read_bytes()
    eq('receipt sha',sha(rc),'84761783b912e30b63c96e5053482bab286fd0c10c79e5a31e9c49a85539693d')
    eq('order sha',sha(order),'114c34926444cb6847342c288dbb2998a234148313679280f1edbcb1ef172223')
    receipt(rc,sha(order))
    refs=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})$',order.decode().replace('\r\n','\n'),re.M)
    eq('ids',[k for k,p,h in refs],["C8","C9","C11","C20","C21","C27","C61","C62","C63","C64","C65","C66","C67","C68","C69","C70","C71","C72","C73","C80","C2457","C3516"])
    data={}
    for k,p,h in refs:
        b=(T/p).read_bytes()
        eq(k+' '+p,sha(b),h)
        data[k]=b
    receipt(data['C21'],sha(data['C20']))
    eq('owner original',sha(data['C11']),'fd57ab7c2108fd512ee76f57571348e2241465caa80485487199a51f2202123f')
    for name,digest in [s.split() for s in data['C27'].decode().splitlines() if s.strip()]:
        eq('07 '+name,sha((Path('C:/Users/12254/.codex/skills')/name/'SKILL.md').read_bytes()),digest)
    b=data['C73']
    eq('Windows bytes CR LF CRLF',[len(b),b.count(b'\r'),b.count(b'\n'),b.count(b'\r\n')],[1151,47,47,47])
    eq('writer original',data['C2457'].decode().splitlines()[47].strip(),"with open(path, 'x', encoding='utf-8') as f:")
    eq('test original',data['C66'].decode().splitlines()[184].strip(),"(cwd/'judgment.json').save((base/'judgment.json').read_bytes())")
    eq('first rejection',data['C70'].decode().splitlines()[20],"clean call/rc observed [['serialization'], 1, 1] expected [[], 1, 0]")
    eq('self unchanged',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('STEP0_PC_CORRECTION_OK')
if __name__=='__main__':
    with (W/'records/step0_posix.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
