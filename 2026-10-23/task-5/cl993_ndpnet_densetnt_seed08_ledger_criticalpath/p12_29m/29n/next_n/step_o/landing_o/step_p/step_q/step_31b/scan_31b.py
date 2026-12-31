"""Source-only scan of this session's named ordinary PC commands and code."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[8]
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
read(D/'PLAN_SCAN31.txt','cc46d7d5f885094277fc91c355ec094afad59ec6eac41ea8f9cc7c0592ce32dd')
m=json.loads(read(D/'records/commands31_index.json','e6d41324c2a8dc3d62e8953bcb7db53fed249860193b3c3cdded4898369be87a'))
ss=[z for name,h in m['slices'] for z in json.loads(read(D/name,h))]
check('command numbers',[i for i,_ in ss]==list(range(278,301)),True)
check('body count',len(m['scripts']),10)
check('records',len(m['outputs']),8)
delete=re.compile(r'(?i)(?<![\w-])(?:Remove-Item|Remove-ItemProperty|Clear-Content|Set-Content|Move-Item|Rename-Item|Stop-Process|del|erase|rm|rmdir|mv|kill|pkill|taskkill|shred|truncate|unlink|rmtree|rename|remove|chmod|chown|takeown|icacls|sudo|shutdown|mkfs|dd|format-volume|stop-service|os\.replace)\b|(?<![>])>{1,2}\s*(?:/dev/null|[A-Za-z]:\\|["\x27])')
calls=re.compile(r'(?i)\b(?:start-process|on_shift|after_handoff|popen|sendall|paramiko|subprocess\.run|execv|execve|execvp|ssh|scp|sftp|rsync|system|killpg|ssh_log\.py|nvidia-smi)\b')
check('read token',bool(delete.search('Get-Item f')),False)
check('single verb delta',bool(delete.search('Remove-Item f')),True)
def scan(k,b):
    for number,line in enumerate(b.splitlines(),1):
        for kind,rx in [('attention',delete),('transport',calls)]:
            for v in rx.finditer(line):print(kind,k,number,v[0][:30])
def section(i):
    if i<=285:return 'premise software build and local interfaces'
    if i<=294:return 'premise software duty and protected scope'
    if i<=297:return 'premise authorized first receipt'
    return 'background next duty only'
for k,(name,h) in m['premises'].items():
    print('premise',k,name,'pinned at original check',h)
orig={}
for i,cmd in ss:
    print('command',i,section(i))
    scan('cmd-'+str(i),m['prefix']+cmd)
    k=str(i)
    if k in m['scripts']:
        path,pin=m['scripts'][k]
        path=str(D/path)
        body=read(T/path,pin)
        orig[Path(path).name]=pin
        print('source',i,Path(path).name,'observed digest matches expected',sha(body)==pin)
        if path.endswith(('.py','.py.in')):scan('tool-'+str(i),body.decode('utf8'))
    if k in m['outputs']:
        stem=str(D/'records'/m['outputs'][k])
        key=re.search(r"\$f=Join-Path \$dd '([^']+\.py)'",cmd)[1]
        pin=orig[key]
        pre=read(T/(stem+'.pre')).decode('utf-8-sig')
        last=read(T/(stem+'.post')).decode('utf-8-sig').splitlines()[-1]
        check('before '+k,pre.startswith('observed '+pin+' expected '+pin+' '),True)
        check('after '+k,last=='actual='+'0'+' expected=0 post='+pin+' unchanged=True',True)
c=json.loads(read(D/'records/control.json','8eea3681aa8c749f382936ecb9af62096f881f46e4d996173a997a71b1d26268'))
check('control roles',len(c['files']),32)
for k,(p,h) in sorted(c['files'].items()):
    f=D/'work'/p
    buf=read(f,h)
    print('control source',k,'observed digest matches expected',sha(buf)==h)
    if k.endswith(('.py','.py.in')):scan('control-'+k,buf.decode('utf-8-sig'))
t=T/'cl_mainline_coord_resume_20261226/takeover'
duty=read(t/'DT_INSTALL_31B1.md',m['premises']['C0'][1])
q=read(t/'CLAIMS_DT_INSTALL_31B1.txt',m['premises']['CR'][1]).decode('utf-8-sig').splitlines()
check('software only',q[1]=='draft sha256 after fill: '+sha(duty) and q[-1]=='RESULT: PASS',True)
r=read(D/'records/first_31b.post').decode().splitlines()
check('delivery',r.count('P12_DT_INSTALL_31B01 1 2026-12-31T03:33:29+08:00 2026-12-31T03:33:34+08:00 outer=0 inner=0 verified software only'),1)
check('attachment',read(D/'records/annex_31b.post').decode().splitlines().count('all ten original roles plus private receipt observed= True expected= True'),1)
print('Scope: 278-300 logged ordinary PC commands, here strings at their original source pins, 32 files and 8 before/after returns. Source tokens only. No operating system trace, private file expansion, prior session or underlying data scan. Previous named code is input to the original pinned build. Tool tail creates only scanner inputs, scanner and local outputs. Actual first command and full audit remain with sole holder.')
