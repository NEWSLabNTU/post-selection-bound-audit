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
read(D/'PLAN_AUDIT_30A.txt','0e359c33bd57a590003b13106088d029423068a3d74ff3076af8e2d4c7e3f99b')
m=json.loads(read(D/'records/commands_30a_index.json','f4b95e692ed9efe5cd66ef66e72c156d091218b7ec68a03cd818f3ab4237b6b0'))
ss=[z for name,h in m['slices'] for z in json.loads(read(D/name,h))]
check('command numbers',[i for i,_ in ss]==list(range(1,82)),True)
check('body count',len(m['scripts']),24)
check('records',len(m['outputs']),12)
delete=re.compile(r'(?i)(?<![\w-])(?:Remove-Item|Remove-ItemProperty|Clear-Content|Set-Content|Move-Item|Rename-Item|Stop-Process|del|erase|rm|rmdir|mv|kill|pkill|taskkill|shred|truncate|unlink|rmtree|rename|remove|chmod|chown|takeown|icacls|sudo|shutdown|mkfs|dd|format-volume|stop-service|os\.replace)\b|(?<![>])>{1,2}\s*(?:/dev/null|[A-Za-z]:\\|["\x27])')
calls=re.compile(r'(?i)\b(?:start-process|on_shift|after_handoff|popen|sendall|paramiko|subprocess\.run|execv|execve|execvp|ssh|scp|sftp|rsync|system|killpg|ssh_log\.py|nvidia-smi)\b')
check('read token',bool(delete.search('Get-Item f')),False)
check('single verb delta',bool(delete.search('Remove-Item f')),True)
def scan(k,b):
    for number,line in enumerate(b.splitlines(),1):
        for kind,rx in [('attention',delete),('transport',calls)]:
            for v in rx.finditer(line):print(kind,k,number,v[0][:30])
def section(i):
    if i<=9:return 'background renewed slot'
    if i<=19:return 'premise 1 old controlled exit'
    if i<=45:return 'background source location with explicit premises in sources_30a'
    if i<=52:return 'premise 2 source comparison'
    if i<=62:return 'premise 2 build and delta'
    if i<=71:return 'premise 3 custody and gate'
    if i<=74:return 'premise 4 control format'
    return 'premise 3 first software delivery'
orig={}
for i,cmd in ss:
    print('command',i,section(i))
    scan('cmd-'+str(i),(m['original_prefix'] if i<45 else m['from_45'])+cmd)
    k=str(i)
    if k in m['scripts']:
        path,pin=m['scripts'][k]
        body=read(T/path,pin)
        orig[Path(path).name]=pin
        print('source',i,Path(path).name,'observed digest matches expected',sha(body)==pin)
        if path.endswith('.py'):scan('tool-'+str(i),body.decode('utf8'))
    if k in m['outputs']:
        stem=m['outputs'][k]
        key=re.search(r"\$f=Join-Path \$d '([^']+\.py)'",cmd)[1]
        pin=orig[key]
        pre=read(T/(stem+'.pre')).decode('utf-8-sig')
        last=read(T/(stem+'.post')).decode('utf-8-sig').splitlines()[-1]
        check('before '+k,pre.startswith('observed '+pin+' expected '+pin+' plan '),True)
        check('after '+k,last=='actual='+('1' if i==18 else '0')+' expected=0 post='+pin+' unchanged=True',True)
c=json.loads(read(D/'records/control.json','3ab356a269ae67ed9ee96981c7f42abf1a9d7f83744bb2c00cc1127080e8d93a'))
check('control roles',len(c['files']),31)
for k,(p,h) in sorted(c['files'].items()):
    f=D/'work'/p
    buf=read(f,h)
    print('control source',k,'observed digest matches expected',sha(buf)==h)
    if k.endswith(('.py','.py.in')):scan('control-'+k,buf.decode('utf-8-sig'))
t=T/'cl_mainline_coord_resume_20261226/takeover'
for k,p,a in [["DT_BUSINESS_30A_r2","e95d889f63fdba8594a332c6179ffc037675b65c5ceff40284acddc0d45611b2","fbc07659edeb68208f310abdf9d09bf5c92f0dce4deebb917a7ebaa65c935fdd"],["DT_PREP_30A1","2bb62a6ab31eac50d2011ca8268de51769b27af4a50b8483b90cfb539a933b28","b6954425853029999aa00e5046bc14030ce103749470555e5f0e5815fc3ae922"],["DT_INSTALL_30A1_r2","6c82ada5ceffd0a77c5ef3a1e3bb37ece1f94e96b4cbd3684f45e39e3292c1a0","15b0281e7af5787560e707c6f2989b68d02026d84f4fd881d18375c2b45bb76d"]]:
    q=read(t/('CLAIMS_'+k+'.txt'),a).decode('utf-8-sig').splitlines()
    check(k,q[-1]=='RESULT: PASS' and q[1]=='draft sha256 after fill: '+p and sha(read(t/(k+'.md')))==p,True)
a=read(D/'records/first_30a.post','6919b5f0f2d530fc895d463545a3e34a97118515f17de4297589f2b48cefea20').decode().splitlines()
check('real return',a[59]=='P12_DT_INSTALL_30A01 1 2026-12-30T10:58:07+08:00 2026-12-30T10:58:11+08:00 outer=0 inner=0 verified software only',True)
check('private review reported',read(D/'records/attachment_30a.post','50161148eed1b2d67d1b32282ec3d8ca9309a6928f6675e6f7be568df3de42f2').decode().splitlines()[59]=='all ten original roles plus private receipt observed= True expected= True',True)
print('Coverage: command bodies 1-81, separately named scripts, associated pre/post records and full control inventory. No OS tracing, hidden imports, stored private domains, wire payloads, previous sessions or historical command replay. Tool and handoff tail by manual supplement.')
