from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
evidence=base/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/access_note_28_01/records/attest.post'
name='DENSE241_CUSTODY_ENGINEERING_AM28'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_oldfour28.json'
mandate_hash='3fd5e56620ec0c077bb74a15869ddff5327dc1a43b00f66895f6704fa48d8903'
claims_hash='1c6fc26b9c32c251b89a040951b1ec55e42a9a0067baf48fb03c337fb2821748'
owner_hash='9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb'
admin_hash='100300c7eaa6167fad7af02e15a66c65f893569e2e1c9e7da33a2b7a8cf54c8c'
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(prop,obs,exp):
    print(prop,'observed=',obs,'expected=',exp,flush=True)
    if obs!=exp:
        print('ADMIN HOLD',prop,flush=True)
        raise SystemExit(2)
def pinned(prop,p,h):
    st=p.lstat()
    ck(prop+' identity',p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and not (getattr(st,'st_file_attributes',0)&1024),True)
    b=p.read_bytes()
    ck(prop+' bytes',sha(b),h)
    return b
def header():
    r=pinned('release receipt',claims,claims_hash).decode('utf-8-sig').splitlines()
    ck('result',r[-1],'RESULT: PASS')
    ck('receipt to release',r[1],'draft sha256 after fill: '+mandate_hash)
    d=pinned('release',mandate,mandate_hash).decode('utf-8-sig')
    o=pinned('owner scope',owner,owner_hash).decode('utf-8-sig')
    a=pinned('delegation',adm/'records/ENGINEERING_DELEGATION_AM28.json','4dc5c17e70a0470d47ef1c649508d2012c2c484194002c22851cf72e276455f4').decode('utf-8-sig')
    return d,r,o,a
def manifest(doc):
    d={}
    for l in doc.splitlines():
        if re.match(r'^C[0-9]+ \| (sha|exec) \| ',l):
            n,k,v,h=l.split(' | ')
            q=int(n[1:])
            ck('no duplicate '+n,q not in d,True)
            d[q]=(k,v,h)
    return d
def loc(s):
    p=base/Path(s).relative_to('T5')
    ck('relative reference',p.is_relative_to(base) and '..' not in p.parts,True)
    return p

import types,ast
def module(path,expected):
    body=pinned(path.name,path,expected)
    m=types.ModuleType(path.stem)
    m.__file__=str(path)
    exec(compile(body,str(path),'exec'),m.__dict__)
    return m
d,r,o,a=header()
c=manifest(d)
g=module(desk.parent/'custody_engineering_am28_01'/'custody28.py','e125f67df87235188fff5943fcf7b48996c053e0676693d7d60acf985cdfed88')
src=pinned('C1925',loc(c[1925][1]),g.WRAPPER)
def program(n):return module(loc(c[n][1]),c[n][2])
def tag():return desk/'auditB'


from unittest.mock import patch
import subprocess
join=module(desk/'join.py','06c0cc5bcce981ea425256ae422844b4a6394993698810bad01dc831baf3e634')
child=desk/'simchild_win.py'
pinned('isolated child',child,'8bba140cb62495d8ddfaf0b8c332539699d64dc5525d98d1a834aa3855118dfd')
hosts=next(ast.literal_eval(n.value) for n in ast.parse(src).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='HOSTS')
(host,)=[h for h in hosts if h.endswith('.241')]
fake=desk/'unrelated'
folder=fake/'sandbox'
example=b'nvidia-smi --help >/dev/null || exit 68\n# OFFLINE ONLY, NON-EXECUTABLE EXAMPLE\n'
stub=[sys.executable,'-IB',str(child),host,'--script',str(fake/'ACK28_once.sh'),'--timeout','160','OFFLINE']
def audit(event,args):
    if event=='subprocess.Popen':
        if args[0]!=stub[0] or args[1] not in (stub,subprocess.list2cmdline(stub)):raise RuntimeError('outside-fixture')
    if event in ('os.system','socket.connect','socket.bind','socket.getaddrinfo','os.startfile'):raise RuntimeError('not-local')
sys.addaudithook(audit)
ticket=sha(b'artificial offline authorization, in no way a release')
alias='LOCAL_ARTIFICIAL'
recorded=[]
def standin_lookup(t,s,p,q):
    ck('offline arguments',(t,s,p,q)==(g.TAG,g.SCOPE,g.ORDER,sha(example)),True)
    recorded.append('mock')
    return ticket
real_run=subprocess.run
def isolated(cmd,**kw):
    ck('declared local transport',cmd==[sys.executable,'-B',str(folder/'ssh_log.py')]+stub[3:8],True)
    ck('offline original command origin',kw['cwd']==base,True)
    recorded.append('local-child')
    trial=real_run(stub,executable=stub[0],cwd=base,capture_output=True,timeout=50)
    print('standin wrapper exit',trial.returncode,'observed, expected 0',flush=True)
    if trial.returncode or trial.stderr:
        print('diagnosis',trial.stderr.decode('utf8','replace'),flush=True)
    return trial
def negative(which,expect,call,*args):
    reason='unexpected-pass'
    try:call(*args)
    except g.Hold as e:reason=str(e)
    ck(which,reason,expect)
with g.Locked(work) as lock:
    lock.chain(desk)
    lock.mkdir(fake)
with g.Locked(fake) as lock:
    lock.mkdir(fake/'records')
    lock.mkdir(fake/'unregistered')
    lock.put(fake/'ACK28_once.sh',example)
    anchor=g.setup(lock,folder,alias,sha(example),src)
    owner,aces=lock.state[folder/'ssh_log']
    g.protect((owner,aces),True)
    negative('overbroad grant','not-private',g.protect,(owner,aces+((0,3,0x1f01ff,'other'),)),True)
with g.Locked(fake) as lock:
    negative('omitted parent','new-parent',lock.put,fake/'unregistered'/'example',b'irrelevant')
    ck('negative no write',os.path.lexists(fake/'unregistered'/'example'),False)
    for n in ('spent','local','out','err','status'):
        ck('test clean '+n,os.path.lexists(fake/'records'/('ACK28.'+n)),False)
    p,q,r=program(3234),program(3233),program(3232)
    with patch.object(subprocess,'run',isolated):
        proof=join.join(lock,g,p,q,r,fake,folder,alias,anchor,host,ticket,standin_lookup,sha(example))
    ck('single route',recorded,['mock','local-child'])
    ck('outer and inner',(proof['local_rc'],proof['original_rc'],proof['accepted']),(0,0,True))
    ck('internal association',(proof['domain'],proof['tag'],proof['n']),(alias,g.TAG,1))
    ck('request origin and receipt',(proof['manifest'],proof['release'])==(anchor,ticket),True)
    negative('same number blocked','index-present',g.unused,folder/'ssh_log')
with g.Locked(fake) as lock:
    lock.chain(folder/'ssh_log'/('0001_'+host))
    ck('permanent link',lock.read(folder/'link.json',4096)==g.canon(proof),True)
    ck('whole index',sha(lock.read(folder/'ssh_log'/'index.jsonl',8192))==proof['index'],True)
    ck('whole metadata',sha(lock.read(folder/'ssh_log'/('0001_'+host)/'meta.json',4096))==proof['meta'],True)
    ck('serviced file count',len([e for e in lock.state if e.is_relative_to(folder)]),6)
print('ADMIN local bytes, custody, internal mapping, actual inner and outer 0, full index and post-close readback verified; three negative checks. No SSH.')
