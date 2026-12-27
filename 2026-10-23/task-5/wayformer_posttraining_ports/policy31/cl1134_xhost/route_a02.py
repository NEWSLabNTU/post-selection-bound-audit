"""Offline CL1134 step 1. Inspect only local Wayformer route records. No network."""
import ast,hashlib,re,os,collections
from pathlib import Path
Q=Path(__file__).resolve().parent
T=Q.parents[2]
D=T/'cl1134_dispatch_wf_nuplan_xhost_step2_118_243'
W=T/'wayformer_posttraining_ports'
C=T/'cl471_wayformer_training'
A=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def eq(k,a,b):
    print(k,'expected',b,'observed',a)
    if a!=b:raise ValueError(k)
def receipt(f,d):
    eq(f.name,sha(f),d)
    c=(f.parent/('CLAIMS_'+f.stem+'.txt')).read_text(encoding='utf-8-sig').splitlines()
    eq('adjacent',(c[1].split()[-1],c[-1]),(d,'RESULT: PASS'))
f=next(D.glob('DISPATCH*.md'))
receipt(f,'c70d04a9fcdf07e39e81936d0d49a43ca46482235342bbd805433d48a8235c1b')
for line in f.read_text(encoding='utf8').splitlines():
    if re.match(r'^C\d+ \| (sha|exec) \| ',line):
        _,kind,name,d=line.split(' | ')
        p=T/name[3:]
        if name.endswith('.md') and p.name.startswith(('REPORT_CL','DISPATCH_CL')):receipt(p,d)
        else:eq(name,sha(p),d)
for p in (A,C/'remote/ssh142.py'):
    tree=ast.parse(p.read_text(encoding='utf8'))
    hosts=[sorted(ast.literal_eval(t.value)) for t in tree.body if isinstance(t,ast.Assign) and any(getattr(n,'id',None)=='HOSTS' for n in t.targets)]
    print('WRAPPER',p.relative_to(T),sha(p),'HOSTS',hosts)
    for i,l in enumerate(p.read_text(encoding='utf8').splitlines(),1):
        if 'a.host not in HOSTS' in l or 'REFUSED host' in l:print(i,l.strip())
roots=[D,T/'cl1116_dispatch_wf_nuplan_cross_host_forward_check',T/'cl443_wayformer_plan_v0_3/out',C,T/'cl704_wayformer_line_roadmap',W]
omit=re.compile(r'(?i)(?:^|[\\/])(?:ssh142_log|ssh_log|\.git|__pycache__|synthetic[^\\/]*|autobot_replay|cl1134_xhost|cl1085_d2b_formal|.*(?:truth|sealed|holdout|heldout|confirmation|labels?|formal_scor|score_store|真值|封存).*)(?:[\\/]|$)')
suffix={'.md','.sh','.bash','.ps1','.py','.txt','.log','.cfg','.ini','.yaml','.yml','.toml','.bat','.cmd','.conf','.rst'}
route=re.compile(r'(?i)(?:ssh|sftp|rsync|scp|host|known_hosts|proxyjump|ssh_config|connect|远程|连法|连接|登录|主机|服务器|传输|跳板|地址|账号|公钥|端口|节点|机器|thsxw@|IP\b)')
token=re.compile(r'(?<![0-9])118(?![0-9])')
ip=re.compile(r'(?<![\d.])(?:[0-9]{1,3}\.){3}118(?![\d.])')
strong=re.compile(r'(?i)(?:ssh|scp|rsync|sftp|thsxw@|host|连接|登录|连法|地址|跳板|公钥|端口|账号|服务器|节点|机器|主机|远程|IP\b).{0,55}(?<!\d)118(?!\d)|(?<!\d)118(?!\d).{0,55}(?:ssh|scp|rsync|sftp|thsxw@|host|连接|登录|连法|地址|跳板|公钥|端口|账号|服务器|节点|机器|主机|远程|IP\b)')
def records(base):
    for dr,dirs,ff in os.walk(base):
        dirs[:]=[k for k in dirs if not omit.search(str(Path(dr,k).relative_to(base)))]
        for name in ff:
            p=Path(dr,name)
            if omit.search(str(p.relative_to(base))) or p.is_symlink():continue
            if p.suffix.lower() in suffix or re.search('(?i)ssh|host|connect|route|access|network|server|xfer|118[^0-9a-f]',p.name) and p.suffix.lower() in ('','.json','.jsonl','.tsv','.csv'):yield p
allfiles=[];hits=[];watch=[]
for base in roots:
    paths=sorted(records(base))
    counts=collections.Counter()
    for p in paths:
        rel=str(p.relative_to(T))
        if token.search(p.name) and route.search(p.name):print('NAME',rel)
        b=p.read_bytes()
        allfiles.append(rel+'\t'+hashlib.sha256(b).hexdigest())
        counts['files']+=1
        if b'118' not in b and b'1\x001\x008' not in b:continue
        content=b.decode('utf-16' if b[:2] in [b'\xff\xfe',b'\xfe\xff'] else 'utf-8-sig','replace')
        for i,l in enumerate(content.splitlines(),1):
            m=token.search(l)
            if not m:continue
            counts['token lines']+=1
            if ip.search(l) or strong.search(l):
                counts['near or IP']+=1
                z=ip.search(l) or strong.search(l)
                hits.append((rel,i,l[max(0,z.start()-36):z.end()+36]))
            if p.suffix.lower()=='.md' and not re.search(r'(?i)(?:[a-z0-9]118[a-z0-9]|CL118\b)',m.string[max(0,m.start()-2):m.end()+1]):
                watch.append((rel,i,l[max(0,m.start()-48):m.end()+48]))
    print('SCOPE',base.relative_to(T),dict(counts))
print('route candidates',len(hits),'other markdown contexts incl duplicates',len(watch))
for tag,items in [('NEAR',hits),('MD',watch)]:
    for f,i,l in items:print(tag,f,i,l.encode('ascii','backslashreplace').decode() if '\x00' in l else l)
with (Q/'records/route_sources_a02.tsv').open('x',encoding='utf8',newline='\n') as out:out.write('\n'.join(allfiles)+'\n')
print('source files',len(allfiles),'END PC ONLY')
