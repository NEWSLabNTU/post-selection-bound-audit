"""Source-only scan of this session's named ordinary PC commands and code."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,"observed",a,"expected",b,flush=True)
    if type(a) is not type(b) or a!=b:raise ValueError(k)
def read(f,h=None):
    if not f.is_relative_to(T) or f.resolve()!=f:raise ValueError('path')
    b=f.read_bytes()
    if h is not None and sha(b)!=h:raise ValueError('pin')
    return b
check("self",sha(read(Path(__file__)))==sys.argv[1],True)
read(D/'PLAN_RECEIPT_30C.txt','4f6e59cae966d2b9470a6c6cbbe11bc9ba0db8985175e687313223866dd3e1d9')
m=json.loads(read(D/'records/calls30c_index.json','bd89fc9f03830146422066dedbf4ef1be30b31db56e23e0f354dbd4edb712c9b'))
ss=[z for name,h in m['parts'] for z in json.loads(read(D/name,h))]
check('command numbers',[i for i,_ in ss]==list(range(82,136)),True)
check('bodies',len(m['sources']),30)
check('drivers',len(m['outputs']),9)
delete=re.compile(r'(?i)(?<![\w-])(?:Remove-Item|Remove-ItemProperty|Clear-Content|Set-Content|Move-Item|Rename-Item|Stop-Process|del|erase|rm|rmdir|mv|kill|pkill|taskkill|shred|truncate|unlink|rmtree|rename|remove|chmod|chown|takeown|icacls|sudo|shutdown|mkfs|dd|format-volume|stop-service|os\.replace)\b|(?<![>])>{1,2}\s*(?:/dev/null|[A-Za-z]:\\|["\x27])')
calls=re.compile(r'(?i)\b(?:start-process|on_shift|after_handoff|popen|sendall|paramiko|subprocess\.run|execv|execve|execvp|ssh|scp|sftp|rsync|system|killpg|ssh_log\.py|nvidia-smi)\b')
check('read token',bool(delete.search('Get-Item f')),False)
check('single verb delta',bool(delete.search('Remove-Item f')),True)
def scan(k,b):
    for number,line in enumerate(b.splitlines(),1):
        for kind,rx in [('attention',delete),('transport',calls)]:
            for v in rx.finditer(line):print(kind,k,number,v[0][:30])
def section(i):
    if 82<=i<=88 or i==99:return 'tool: previous scan'
    if 89<=i<=98:return 'premise 4: business registration and dispatch'
    if 100<=i<=104:return 'background: lower-level code locations'
    if i<=114:return 'premise 4: independent grant and observation preparation'
    if i<=129:return 'premise 4: local stops and diagnostics'
    return 'premise 4: original command observation receipt'
bindings={}
for i,cmd in ss:
    print('command',i,section(i))
    base=D.parent if i<92 or i==99 else D
    scan('command-'+str(i),(m['original'] if base==D.parent else m['active'])+cmd)
    if str(i) in m['sources']:
        name,digest=m['sources'][str(i)]
        val=read(base/name,digest)
        check('local source '+name,sha(val)==digest,True)
        bindings[name]=digest
        if name.endswith('.py'):scan('code-'+str(i),val.decode())
    if str(i) in m['outputs']:
        ref,source=m['outputs'][str(i)]
        pre=read(base/'records'/(ref+'.pre')).decode()
        check('pre '+ref,pre.startswith('observed '+bindings[source]+' expected '+bindings[source]+' plan '),True)
        if i==97:
            print('Business terminal state intentionally outside this administrative cutoff')
            continue
        post=read(base/'records'/(ref+'.post')).decode().splitlines()
        exitcode=1 if i in {115,126} else 0
        check('after '+ref,post[-1]=='actual='+str(exitcode)+' expected=0 post='+bindings[source]+' unchanged=True',True)
        if i==115:check('earlier diagnostic',post[0].split()[:3],['STOP','GATE','TypeError'])
        if i==126:check('before v6',post[0].split()[:3],['STOP','APPENDIX','ValueError'])
        if i==98:check('sent',post[0].startswith('P12_DT_30A01 2 wrapper request exact observed=True expected=True 2026-12-30T11:04:17.954+08:00 pending at check True '),True)
        if i==134:
            line='P12_DT_30A01_PID 1 PAIR_VERIFIED_IN_CUSTODY outer=0 inner=0 2026-12-30T11:17:38+08:00 2026-12-30T11:17:39+08:00'
            check('observer',post[0]==line,True)
            check('changed identifier',post[0]==line.replace('30A01','29Q05'),False)
import difflib
for original in ('observe30c','page_obs30c'):
    for n in ('_r2','_r3'):
        prev=original+('' if n=='_r2' else '_r2')+'.py'
        after=original+n+'.py'
        left,right=[read(D/x,bindings[x]).decode().splitlines(True) for x in (prev,after)]
        diff=''.join(difflib.unified_diff(left,right,fromfile=prev,tofile=after))
        f=D/'records'/(original+n+'.diff')
        with f.open('xb') as h:h.write(diff.encode())
        check('held difference '+f.name,read(f)==diff.encode() and bool(diff),True)
print('Control and observer wrappers covered in their own signed private records. No system tracing. Local preparation, later receipt gate, original handle wait and any later orders excluded from this scan.')
