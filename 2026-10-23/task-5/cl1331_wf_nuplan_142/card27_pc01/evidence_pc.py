"""Pin resolution and preserve the original diagnostic. Build only the local receipt-path adapter."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
from difflib import unified_diff
import json,traceback
H=Path(__file__).resolve().parent
ROOT=H.parents[1]
TK=ROOT/'cl_mainline_coord_resume_20261226/takeover'
R=TK/'RESOLVE_CARD27_142_PC_20261227.md'
C=TK/('CLAIMS_'+R.stem+'.txt')
def sha(raw):return sha256(raw).hexdigest()
def eq(k,x,y):
    print(k,'observed',repr(x),'expected',repr(y),flush=True)
    if x!=y:raise ValueError(k)
def read(p,h):
    b=p.read_bytes()
    eq(str(p.relative_to(ROOT)),sha(b),h)
    return b
def new(name,b):
    with (H/name).open('xb') as f:f.write(b)
    read(H/name,sha(b))
def main():
    c=read(C,'c704355aeb1e226674937f78858e95c5f0f96057dc52493b05da15f3f1e00eef')
    r=read(R,'b928e0812128e2ddc287270356d22d91330508c9c7eead5e521998e278ff5960')
    eq('resolve after fill',c.decode().splitlines()[1],'draft sha256 after fill: '+sha(r))
    eq('resolve receipt',c.decode().splitlines()[-1],'RESULT: PASS')
    pins={}
    for line in r.decode().splitlines():
        if ' | sha | ' in line:
            k,_,p,h=line.split(' | ')
            pins[k]=read(ROOT/p[3:],h)
    eq('resolution sources',len(pins),15)
    sent=json.loads(pins['C2026'])
    eq('delivered order',sent['dispatch'][1],sha(pins['C2024']))
    eq('delivered receipt',sent['receipt'][1],sha(pins['C2025']))
    eq('assigned role',sent['role'],'wf142')
    eq('thread',json.loads(sent['sent'][0]['text'])['threadId'],'01a26fb5-7104-7da0-8102-6bb476b7b4fa')
    raw=pins['C2028'].decode().splitlines()
    print('Original diagnosis, first output and original PowerShell command retained')
    print(raw[99])
    print(pins['C2031'].decode())
    print(next(x for x in raw if x.startswith('17703 ')))
    with (Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl').open('rb') as f:
        for i,line in enumerate(f,1):
            if i==17703:
                print(json.loads(line)['payload']['input'])
                break
    original=pins['C2029']
    path=b'records/check_pc.txt'
    eq('local link count',original.count(path),1)
    adapter=original.replace(path,b'records/scan_fixed.txt')
    new('prior_fixed.py',adapter)
    diff=list(unified_diff(original.decode().splitlines(True),adapter.decode().splitlines(True),
                           fromfile='bind_live.py',tofile='prior_fixed.py'))
    new('prior.diff',''.join(diff).encode())
    print('PASS resolution identities and raw diagnostic only')
if __name__=='__main__':
    with (H/'records/diagnosis.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
