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
m=json.loads(read(D/'records/commands31b3_index.json','3223c5b2ae172e010d4cd3b8ecc11470b4df08a3d540708c7777eecb259dfbb2'))
session=Path('C:/Users/12254/.codex/sessions/2026/12/14/rollout-2026-12-14T20-16-31-01a2747b-aabd-7103-94aa-b78314d8e14e.jsonl')
with session.open('rb') as f:
    f.seek(-5000000,2)
    f.readline()
    ss=[]
    for raw in f:
        if not b'2026-12-31T05:' in raw[:42] or not raw.endswith(b'\n'): continue
        frame=json.loads(raw)
        if not '2026-12-31T05:00:00.000Z'<=frame['timestamp']<='2026-12-31T05:10:49.999Z':continue
        if frame['type']!='response_item':continue
        obj=frame['payload']
        if obj.get('type')=='custom_tool_call' and obj.get('name')=='exec':
            ss.append((frame['timestamp'],obj['input']))
check('command count',len(ss),25)
check('body count',len(m['scripts'])+len(m['commands']),14)
check('records',len(m['audit']),6)
delete=re.compile(r'(?i)(?<![\w-])(?:Remove-Item|Remove-ItemProperty|Clear-Content|Set-Content|Move-Item|Rename-Item|Stop-Process|del|erase|rm|rmdir|mv|kill|pkill|taskkill|shred|truncate|unlink|rmtree|rename|remove|chmod|chown|takeown|icacls|sudo|shutdown|mkfs|dd|format-volume|stop-service|os\.replace)\b|(?<![>])>{1,2}\s*(?:/dev/null|[A-Za-z]:\\|["\x27])')
calls=re.compile(r'(?i)\b(?:start-process|on_shift|after_handoff|popen|sendall|paramiko|subprocess\.run|execv|execve|execvp|ssh|scp|sftp|rsync|system|killpg|ssh_log\.py|nvidia-smi)\b')
check('read token',bool(delete.search('Get-Item f')),False)
check('single verb delta',bool(delete.search('Remove-Item f')),True)
def scan(k,b):
    for number,line in enumerate(b.splitlines(),1):
        for kind,rx in [('attention',delete),('transport',calls)]:
            for v in rx.finditer(line):print(kind,k,number,v[0][:30])
for stamp,cmd in ss:
    role='premise build' if stamp<'2026-12-31T05:08' else 'premise sole duty'
    print('command',stamp,role,sha(cmd.encode()))
    scan(stamp,cmd)
for label,body in m['commands']:scan('helper-'+label,body)
for k,(name,h) in m['premises'].items():print('premise',k,name,'pinned at original check',h)
for key,h in m['scripts'].items():
    body=read(D/(key+'.py'),h)
    print('source',key,'observed digest matches expected',sha(body)==h)
    scan('tool-'+key,body.decode())
for item in m['audit']:
    key,=[k for k in m['scripts'] if item.startswith(k)]
    pin=m['scripts'][key]
    pre=read(D/'records'/(item+'.pre')).decode('utf-8-sig')
    last=read(D/'records'/(item+'.post')).decode('utf-8-sig').splitlines()[-1]
    check('before '+item,pre.startswith('observed='+pin+' expected='+pin+' '),True)
    check('after '+item,last=='actual=0 expected=0 post='+pin+' unchanged=True',True)
for k,role in [('assemble','build_31b03'),('controls','control_31b03')]:
    check('saved construction '+k,read(D/'records'/(k+'.post')).decode('utf8').splitlines()[-1],
        'No transport, private instance, approval or reservation.' if k=='assemble' else 'CONTROLS ONLY. NO INSTALLATION OR SLOT.')
c=json.loads(read(D/'records/control.json','e97bbdfee1a3154e4faf60a20ac68a287e1472ca2da5416069c334c4bf37b529'))
check('control roles',len(c['files']),36)
for k,(p,h) in sorted(c['files'].items()):
    f=D/'work'/p
    buf=read(f,h)
    print('control source',k,'observed digest matches expected',sha(buf)==h)
    if k.endswith(('.py','.py.in')):scan('control-'+k,buf.decode('utf-8-sig'))
t=T/'cl_mainline_coord_resume_20261226/takeover'
duty=read(t/'DT_INSTALL_31B3.md',m['premises']['C0'][1])
q=read(t/'CLAIMS_DT_INSTALL_31B3.txt',m['premises']['CR'][1]).decode('utf-8-sig').splitlines()
check('software only',q[1]=='draft sha256 after fill: '+sha(duty) and q[-1]=='RESULT: PASS',True)
r=read(D/'records/first_31b03_original.post').decode().splitlines()
check('delivery',r.count('P12_DT_INSTALL_31B03 1 2026-12-31T13:10:42+08:00 2026-12-31T13:10:48+08:00 outer=0 inner=0 verified software only'),1)
check('attachment',read(D/'records/page_31b03_gate.post').decode().splitlines().count('all ten original roles plus private receipt observed= True expected= True'),1)
print('Scope',m['plan'],'Source tokens only. Tool setup, local display, records and scanner tail not part of delivery. No operating system trace, protected materials or business data.')
