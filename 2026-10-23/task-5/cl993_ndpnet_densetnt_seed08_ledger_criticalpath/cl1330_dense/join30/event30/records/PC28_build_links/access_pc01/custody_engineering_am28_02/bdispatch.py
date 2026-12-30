from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
evidence=base/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/access_note_28_01/records/attest.post'
name='DENSE241_PRIVATE_B_ONCE_AM28'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_oldfour28.json'
mandate_hash='19326d55d008585111c6226981d1309f07ec2436b79f59d32cc2a833d9c15a1f'
claims_hash='fd2b4ce29b5de47e12d8e46de5f986372b7d34d18bc3c54498a624c5bbe1dc1a'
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

import ast,types,datetime
holder='01a2747b-aabd-7103-94aa-b78314d8e14e'
issuer='01a278fd-4f4d-72d1-9018-7cd1f5bd5826'
alias='DENSE_ACK28_PRIVATE_B'
folder=desk/'auditB'
report=desk/'PRIVATE_EXEC_B.md'
adjacent=desk/'CLAIMS_PRIVATE_EXEC_B.txt'
scope='DenseTNT-CL1330-T1-a01'
tag='DENSE241_ACK28_01'
review='c75bb763b4ed33a5a19b83f6848bb486a3d517efb8c24f021408b0e0a973b887'
requested='72acf611b21181e43c17f640969d9d8654d98bb58e6a7581c6729bbcac52d628'
order='31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd'
document_hash='3d5c94ece4aa4bd21b96fb6e3a925c42c65073e90bf8779a77552f6faf740bca'
receipt_hash='36f69360f16748bf59367485f1dfcc3f50b43a7699935e25c847bda0dfdf42ce'
for nm,hh in [('complete_scan.post','45a44387023c23bb784b64255c16ba87b7ac75b331da443e03f57d75e7b0b51f'),('scan_complete_review.txt','8e416a43958d7f7b7cef02fb4f3aa640876ae0e84b967f6aa8b9a5c949266668')]:
    pinned(nm,rec/nm,hh)
def get_doc():
    d,r,o,a=header()
    user=json.loads(o)
    rights=json.loads(a)
    ck('joint origin',user['thread']==rights['thread']==issuer,True)
    ck('original item',user['message'],'01a2b889-85d1-78d3-92c8-b8cbab3f3711')
    ck('engineering right',rights['message'],'01a2ba68-2300-7c00-82a5-411f026d19a6')
    ck('user answer',user['source']['answer'],'同意，限缺项各一次')
    ck('custodian only','DenseTNT 只由原保管人办' in user['source']['question'],True)
    ck('B scope',all(t in d for t in (tag,scope,alias,requested,order,'统筹独占时段','无撤回','无在途','未耗用','旧现场令及实例 A 已终止不可用')),True)
    return d,r
def bind(doc,receipt,expected,label):
    tab=manifest(doc)
    ck(label+' count',len(tab),expected)
    ck(label+' flags','flags: 0' in receipt and receipt[-1]=='RESULT: PASS',True)
    for n,(k,v,h) in tab.items():
        ref=[t for t in receipt if t.startswith('C'+str(n)+' '+k+' ')]
        ck(label+' receipt '+str(n),len(ref)==1 and ref[0].endswith('expected '+h+' | observed '+h+' | MATCH'),True)
    return tab
d,r=get_doc()
outer=bind(d,r,25,'authority')
doc=pinned('B access',report,document_hash).decode('utf8')
orig=pinned('B acceptance',adjacent,receipt_hash).decode('utf-8-sig').splitlines()
ck('private gate link',orig[1],'draft sha256 after fill: '+document_hash)
private=bind(doc,orig,49,'attachment')
access=doc.split(chr(96)*3+'access\n')[1].split(chr(96)*3)[0].splitlines()
ck('B rows',len(access),120)
execids=sorted(n for n,(k,v,h) in private.items() if k=='exec')
ck('B programs',execids,[3232,3233,3234,3263,5710,5711,5712])
ck('authorized exact run set',sorted((('241' if n==3263 else 'pc'),private[n][1]) for n in execids)==sorted(tuple(row.split(' # ')[0].split(' | ')[1:]) for row in access if row.startswith('RUN | ')),True)
ck('host no write',any(row.startswith('WRITE | 241 | ') for row in access),False)
ck('three historical items',sum(row.startswith('READ | 241 | ') and 'ack-sent' in row for row in access),3)
ck('private log',loc(private[5710][1])==folder/'ssh_log.py' and private[5710][1]!=outer[1925][1] and private[5710][2]==outer[1925][2],True)
ck('C114',outer[114][2],review)
ck('C3088',outer[3088][2],order)
ck('C3263',outer[3263][2],requested)
seen={}
for name,table in [('main',outer),('B',private)]:
    for i,(kind,address,h) in table.items():
        if i in outer and i in private:ck('common C'+str(i),outer[i][1:]==private[i][1:],True)
        if address in seen:ck('same pinned C'+str(i),sha(seen[address]),h)
        else:seen[address]=pinned(name+' C'+str(i),loc(address),h)
def data(m,n):return seen[m[n][1]]
cert=data(outer,114)
ck('custody attestation equality',cert==(rec/'safe_admin.txt').read_bytes(),True)
ck('C114 program evidence',all(('C%d technical code or local fixture evidence SHA256 '%n+private[n][2]).encode() in cert for n in (5710,5711,5712,5731,5732,5733,5734,5735)),True)
for n in (59,84,116):ck('same original PC role '+str(n),json.loads(data(outer,n))['thread'],holder)
ck('last role report',review in json.loads(data(outer,116))['report'],True)
ck('unmodified binary',data(outer,1925)==data(private,5710),True)
ck('request length and origin',len(data(private,3263))==4982 and loc(private[3263][1])==work/'ACK28_once.sh',True)
hosts=next(ast.literal_eval(n.value) for n in ast.parse(data(private,5710)).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='HOSTS')
(host,)=[v for v in hosts if v.endswith('.241') and v in d]
def module(n):
    k,v,h=private[n]
    ck('permitted component '+str(n),k=='exec' and n in (3232,3233,3234,5711,5712),True)
    m=types.ModuleType('C'+str(n))
    m.__file__=str(loc(v))
    exec(compile(seen[v],m.__file__,'exec'),m.__dict__)
    return m
g,j,q,p,x=[module(n) for n in (5711,5712,3233,3234,3232)]
ck('role and order',(q.TAG,q.SCOPE,q.ORDER)==(tag,scope,order),True)
ck('actual request length and wrapper',g.REQUEST==requested and g.WRAPPER==private[5710][2],True)
ck('not former release',mandate_hash!=g.PREVIOUS,True)
def lookup(job,study,prior,request):
    doc2,r2=get_doc()
    ck('original dispatch unchanged',doc2==d and r2==r,True)
    ck('exact lookup',(job,study,prior,request)==(tag,scope,sha(data(outer,3088)),sha(data(outer,3263))),True)
    ck('current receipt proof',sha(pinned('receipt at handoff',claims,claims_hash)),claims_hash)
    return sha(pinned('release at handoff',mandate,mandate_hash))

with g.Locked(work) as lock:
    lock.chain(rec)
    lock.chain(work/'records')
    anchor=lock.read(rec/'initial.anchor',64).decode('ascii')
    ck('anchor manifest',anchor==private[5725][2],True)
    for n in (5711,5712):
        point=loc(private[n][1])
        lock.chain(point.parent)
        ck('held '+str(n),sha(lock.read(point,65536)),private[n][2])
    for leaf in ('spent','local','out','err','status'):
        ck('unspent '+leaf,os.path.lexists(work/'records'/('ACK28.'+leaf)),False)
    print('custodian moment',datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),flush=True)
    binding=j.join(lock,g,p,q,x,work,folder,alias,anchor,host,mandate_hash,lookup,requested)
    ck('bound to B',binding['tag']==tag and binding['domain']==alias and binding['release']==mandate_hash,True)
    ck('link and release',json.loads(lock.read(folder/'link.json',4096))==binding,True)
    status=json.loads(lock.read(work/'records'/'ACK28.status',2048))
    ck('same status',all(status[k]==binding[k] for k in ('n','original_rc','local_rc','accepted')),True)
    meta=json.loads(lock.read(folder/'ssh_log'/'index.jsonl',8192))
    ck('same metadata',meta['n']==binding['n'] and meta['host']==host and meta['rc']==status['original_rc'],True)
    stamp=[datetime.datetime.fromisoformat(meta[k]).astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat() for k in ('start','end')]
    ck('status labels',list(status['seeds'])==x.KEYS,True)
print('ADMIN B',status['n'],'local',status['local_rc'],'station',status['original_rc'],'accepted',status['accepted'],*stamp)
for k in x.KEYS:print('ADMIN',k,status['seeds'][k])
if not status['accepted']:raise SystemExit(70)
