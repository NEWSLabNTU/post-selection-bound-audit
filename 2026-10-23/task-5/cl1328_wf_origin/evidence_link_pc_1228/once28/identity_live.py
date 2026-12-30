"""Execute just the single dispatch C3187 on the authority of C34. No retry or service."""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import json,ast,sys,os,re,subprocess
d=Path(__file__).resolve().parent
t=Path.cwd()
rec=d/'records'
order='0ec370c5693a7482af12d3784235279cce3dee4a4ec561b977cf43f001884ad9'
auth='762147641c4d378ff667c3047876a4a6d39baee2da40fd1c50a832097d4e1546'
request='600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622'
wrap='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
pc='0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728'
thread='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
purpose='READ_WF241_IDENTITY_ONLY_20261228'
def at():return datetime.now().astimezone().isoformat(timespec='seconds')
def check(label,exp,obs):
    print(label,'expected',exp,'observed',obs,file=f,flush=True)
    if type(exp)!=type(obs) or exp!=obs:
        print('HOLD',label)
        raise SystemExit(2)
def sha(b):return sha256(b).hexdigest()
def fetch(path,pin):
    check(path.name+' bound',True,path.resolve(strict=True)==path)
    b=path.read_bytes()
    check(path.name,pin,sha(b))
    return b
def mark(path,value):
    with path.open('xb') as s:
        s.write((json.dumps(value,sort_keys=True,allow_nan=False)+'\n').encode())
        s.flush()
        os.fsync(s.fileno())
with (rec/'identity_live.txt').open('x',encoding='utf8',newline='\n') as f:
    print('PC begin',at(),file=f,flush=True)
    check('T5',True,t==Path('D:/Codex/2026-10-23/task-5') and d==t/'cl1328_wf_origin/evidence_link_pc_1228/once28')
    root=t/'cl_mainline_coord_resume_20261226/takeover'
    od=fetch(root/(purpose+'.md'),order).decode('utf8')
    ack=fetch(root/('CLAIMS_'+purpose+'.txt'),auth).decode('utf8').splitlines()
    check('draft','draft sha256 after fill: '+order,ack[1])
    check('end','RESULT: PASS',ack[-1])
    refs=re.findall(r'^(C\d+) \| (sha|exec) \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',od,re.M)
    check('all dispatched references',20,len(refs))
    check('receipt text only',20,sum(ack.count(f'{k} {fn} {t/path} expected {pin} | observed {pin} | MATCH')==1 for k,fn,path,pin in refs))
    claims={k:(t/path,pin) for k,fn,path,pin in refs}
    check('own original operator',True,os.environ.get('CODEX_THREAD_ID')==thread)
    check('sole executable pins',True,{k:pin for k,fn,path,pin in refs if fn=='exec'}=={'C1925':wrap,'C3187':request,'C3210':pc})
    wrapper=claims['C1925'][0]
    src=claims['C3187'][0]
    wrapper_bytes=fetch(wrapper,wrap)
    b=fetch(src,request)
    pv=fetch(claims['C3210'][0],pc)
    check('original host account',True,b"'thsxw@' + a.host" in wrapper_bytes and b"'10.4.42.241'" in wrapper_bytes)
    check('original operator binding',True,("THREAD='"+thread+"'").encode() in b and b"need(socket.gethostname()=='newslab-server-241'" in b and b'os.getuid()==os.geteuid()==1000090' in b)
    check('original authority item 1',True,claims['C3079'][1]=='9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb')
    check('admission tests',True,claims['C3194'][1]=='ccc4b5984652989e14eb6b439de61cb92e7e87ae8c029f9898a7c6a48a18997f' and claims['C3206'][1]=='04ce772cbe87150239e22659fe8bba8fc2ad1cfb469ef7f732935f006229f952')
    # No station main or collector is invoked in this interpreter.
    tree=ast.parse(b.split(b"<<'WF28_ONLY'\n")[1].split(b'\nWF28_ONLY\n')[0])
    check('guard',True,isinstance(tree.body[-1],ast.If))
    tree.body.pop()
    ns={'__name__':'pc_identity_only'}
    exec(compile(tree,'<bound validation definitions>','exec'),ns)
    verify={'__name__':'pc_receipt'}
    exec(compile(pv,'<pc_receipt>','exec'),verify)
    check('mode','IDENTITY',ns['MODE'])
    check('approved paths only',True,len(ns['allowed']('IDENTITY'))==29 and all('private' not in v.lower() for v in ns['allowed']('IDENTITY')))
    check('authenticated dispatch with no previous use',True,not os.path.lexists(rec/'identity_claim.json') and not os.path.lexists(rec/'identity_slot.json'))
    mark(rec/'identity_claim.json',dict(order=order,request=request,at=at(),use='IDENTITY_ONLY',once=True))
    log=wrapper.parent/'ssh_log'
    nums=[]
    for p in log.iterdir():
        if p.is_dir():
            s=p.name.partition('_')[0]
            if not s.isdecimal():check('number format',True,False)
            nums.append(int(s))
    n=len(nums)+1
    check('old order contiguous',True,sorted(nums)==list(range(1,n)))
    check('free next number',True,n not in nums)
    dest=log/('%04d_10.4.42.241'%n)
    check('new slot vacant',False,os.path.lexists(dest))
    cmd=['python','-IB','-X','utf8',str(wrapper),'10.4.42.241','--script',str(src),'--timeout','160']
    mark(rec/'identity_slot.json',dict(at=at(),order=order,n=n,argv=cmd,sha=request))
    check('exact original command bytes',True,sha(src.read_bytes())==request and sha(wrapper.read_bytes())==wrap)
    print('single launch',at(),n,file=f,flush=True)
    print('single launch',at(),n,flush=True)
    # The original wrapper keeps the complete raw receipt. No echo of station streams.
    res=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,stdin=subprocess.DEVNULL,check=False)
    print('returned',at(),'wrapper exit',res.returncode,'wrapper out/err lengths',len(res.stdout),len(res.stderr),file=f,flush=True)
    print('return',n,at(),'wrapper',res.returncode,flush=True)
    if res.returncode!=0:
        with (rec/'identity_wrapper_hold.bin').open('xb') as z:z.write(res.stdout+b'\n'+res.stderr)
    check('wrapper exit',0,res.returncode)
    m=(dest/'meta.json').read_bytes()
    meta=json.loads(m)
    print('slot',n,'start',meta['start'],'end',meta['end'],'actual',meta['rc'],file=f,flush=True)
    print('slot',n,'start',meta['start'],'end',meta['end'],'actual',meta['rc'],flush=True)
    so=(dest/'stdout.txt').read_bytes()
    se=(dest/'stderr.txt').read_bytes()
    result=verify['inspect_once'](n,request,res.returncode,'IDENTITY',b,m,so,se,ns['validate'])
    check('effective receipt','IDENTITY_STATUS_ONLY',result)
    check('request bytes held',True,sha(src.read_bytes())==request and sha(wrapper.read_bytes())==wrap)
    check('validated independent copy',True,sha(claims['C3210'][0].read_bytes())==pc)
    doc=json.loads(so)
    for seed,row in zip(('06','07','08'),doc['rows']):
        print(seed,row,file=f,flush=True)
        print(seed,row)
    print('IDENTITY_STATUS_ONLY',n,at(),file=f,flush=True)
