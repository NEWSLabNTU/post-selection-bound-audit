"""Offline custodian. External independent review and host proofs required for issuance."""
import csv,io,zipfile,calendar,sys,json,time,datetime
from types import ModuleType,SimpleNamespace as NS
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
import journal as j
from journal import H,need,enc,put,read,ORDER,D,T,PC,EXEC
SEEDS=(20261006,20261007,20261008)
R=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review'
I=T/'cl1330_wf241_cuda_issuer'
BASE='/home/thsxw/cl788/wf1302b'
MAN='d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87'
ARGS='d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b'
OUTER='008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb'
NSX=10**9
def name(s):
    need(type(s) is int and s in SEEDS)
    return 'wf%d_a01'%s
def get(p,h):
    raw=p.read_bytes()
    need(H(raw)==h)
    return raw
def obj(raw):
    o=json.loads(raw)
    need(type(o) is dict and enc(o)==raw)
    return o
def mod(n,b):
    a=ModuleType(n)
    exec(compile(b,n+'.py','exec',dont_inherit=True),a.__dict__)
    return a
def snapshot(s,ticket):
    name(s)
    idx=get(I/'ISSUED_CL1330.tsv','302d7cc582baf6870077938dc077ec60a84c2f2579f52478cc16ae1bd1e1b436')
    issued={r['file']:get(I/r['file'],r['sha256']) for r in csv.DictReader(io.StringIO(idx.decode()),delimiter='\t')}
    need(len(issued)==17 and issued['review/decision.txt']==get(D/'OWNER_WF241.md',ORDER))
    raw=get(R/'WF241_B_REVIEW.zip','c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        draft=lambda k:z.read('draft/'+k+'.review')
        m=NS(**{n:mod(n,draft(n+'.py')) for n in ('desktop','caller241','verify_binding')})
        code={}
        for line in z.read('review/CODE43.projected.sha256').decode().splitlines():
            sha,k=line.split('  ')
            code[k]=issued['code/'+k] if k=='cl449/realbind.py' else draft('code/'+k)
            need(H(code[k])==sha)
        for n in ('realbind','codefiles','receipt'):setattr(m,n,mod(n,code['cl449/'+n+'.py']))
        sign=issued['sign.json']
        table=obj(sign)
        owners={i:issued['authority/%d.owner.json'%i] for i in SEEDS}
        d=table['systems']
        for i,b in owners.items():
            need(b==enc(dict(owner='陆一铭',signed_at='2026-12-20T19:53:49.264+08:00',
                 decision_path=BASE+'/review/decision.txt',seed=i,attempt=name(i),scope=m.caller241.SCOPE,
                 decision_sha256=ORDER,sign_sha256=H(sign),binding=d[str(i)]['binding'],release=d[str(i)]['release'])))
        x=NS(seed=s,owners=owners,owner=owners[s],binding=issued['%d.json'%s],release=issued['authority/%d.release.json'%s],
             unlock=issued['authority/%d.unlock.json'%s],sign=sign,code=code,recheck=draft('RECHECK.tsv'),
             arguments=issued['arguments.tsv'],outer=issued['outer.py'],approved_arguments=ARGS,approved_outer=OUTER,
             unbound_real=draft('code/cl449/realbind.py'),launcher=draft('launch241.py'),template=draft('outer.py'),
             decision=issued['review/decision.txt'],registration=draft('plan.md'),runtime_pins=[table['python'],table['packages']],
             approved_plan_path=BASE+'/plan.md',ticket=ticket,verified_code_manifest=MAN,
             final_unlock_hashes={i:d[str(i)]['unlock'] for i in SEEDS})
    return x,m
def prior(root,s,approval):
    rows=[]
    for i in SEEDS[:SEEDS.index(s)]:
        p=root/name(i)
        need(not (p/'HOLD').exists())
        b=(p/'closed').read_bytes()
        a=obj(b)
        t=read(p/'ticket')
        need(t['prior']==rows and t['seed']==i and t['approval_sha']==approval and t['order_sha']==ORDER)
        need(a['ticket_sha']==H(enc(t)) and a['status']=='ACCOUNTED_DECLARATION_ONLY' and a['seed']==i)
        need(read(p/'lock')==['SUCCESS_LOCKED',name(i),a['public_sha']])
        need(read(p/'outcome.verified')['pre']==t['prelog_sha']==H((p/'pre').read_bytes()))
        for k in ('terminal','public','admin'):get(p/k,a[k+'_sha'])
        rows.append(dict(seed=i,digest=H(b),previous=rows[-1]['digest'] if rows else None,
                         **{k:a[k] for k in ('public_sha','admin_sha','terminal_sha')}))
    return rows
def prepare(root,s,approval,admission,append,moment):
    a=name(s)
    for i in SEEDS[SEEDS.index(s):]:need(not (root/name(i)).exists())
    rows=prior(root,s,approval)
    x,m=snapshot(s,None)
    args=m.verify_binding.verify(x,m.desktop)[1]
    common=dict(seed=s,attempt=a,pc_session=PC,executor=EXEC,order_sha=ORDER,approval_sha=approval,
                args_sha=ARGS,outer_sha=OUTER,manifest=MAN,binding=H(x.binding),prior=rows)
    pre=enc(dict(common,args=args,script_sha=m.caller241.SHELL,admission_sha=H(admission),pre_ns=moment))
    ticket=enc(dict(common,prelog_sha=H(pre),issued_s=moment//NSX,expires_s=moment//NSX+1800,
                    watcher_armed=True,exclusive_access_verified=True,clear=True))
    x.ticket=ticket
    ident=m.caller241.bind(x,m)
    need(ident['args']==args and all(ident[k]==v for k,v in common.items() if k in ident))
    folder=root/a
    folder.mkdir()
    put(folder/'admission',admission)
    put(folder/'pre',pre)
    put(folder/'watch',enc(dict(attempt=a,first='preserve before disposition',pre=H(pre))))
    append(s,'pre',H(pre),obj(x.binding)['labels']['h5_sha256'])
    need(read(folder/'pre.verified')['pre']==H(pre))
    put(folder/'ticket',ticket)
    put(folder/'linked',enc(dict(pre=H(pre),ticket=H(ticket),attempt=a)))
    need(get(folder/'ticket',read(folder/'linked')['ticket'])==ticket)
    return ticket

class Desk:
    def __init__(self,root,s):
        self.s,self.a=s,name(s)
        self.p=root/self.a
        need(not (self.p/'HOLD').exists())
        l=read(self.p/'linked')
        ticket=get(self.p/'ticket',l['ticket'])
        t=self.t=obj(ticket)
        self.x,self.m=snapshot(s,ticket)
        v=self.ident=self.m.caller241.bind(self.x,self.m)
        b=obj(get(self.p/'pre',l['pre']))
        need(t['prelog_sha']==l['pre']==read(self.p/'pre.verified')['pre']==read(self.p/'watch')['pre'])
        need(t['attempt']==self.a==l['attempt'] and t['order_sha']==ORDER and t['seed']==s)
        need(t['prior']==prior(root,s,t['approval_sha']))
        need(all(t[k]==b[k]==v[k] for k in ('binding','args_sha','outer_sha','manifest')))
        need(b['args']==v['args'] and b['script_sha']==v['script_sha'])
        get(self.p/'admission',b['admission_sha'])
        need(t['pc_session']==b['pc_session']==PC and t['executor']==b['executor']==EXEC)
        self.pre=NS(**v,pc=NS(role='科研（10）',session=PC,exclusive_access_verified=t['exclusive_access_verified']),
                    executor=EXEC,approved=t['approval_sha']==b['approval_sha'],precommitted=True,
                    operationally_admitted=t['clear'],code_verified=True,digest=l['pre'])
    def authenticated_snapshot_and_fixed_modules(self,a):
        need(a==self.a)
        return self.x,self.m
    def first_for(self,a):
        need(a==self.a)
        return tuple(read(self.p/'lock')) if (self.p/'lock').exists() else None
    def authenticated_public_event(self,pre,raw):
        first=obj(self.first)
        return first['attempt']==self.a and first['seed']==self.s and first['public_sha']==H(raw)
    def preserve_first_or_hold(self,pre,prior_lock,lock,e):
        need(not prior_lock)
        put(self.p/'lock',enc(lock))
        return self.first_for(self.a)==lock
    def observe(self,first,public):
        self.first=first
        lock=self.m.caller241.observe(self,self.m.desktop,self.pre,public)
        put(self.p/'first',first)
        put(self.p/'public',public)
        need(lock==('SUCCESS_LOCKED',self.a,H(public)))
    def match_precommit(self,pre,ident,ledger,server,public):
        return (ident==self.ident and pre.digest==ledger.prelog_sha==self.t['prelog_sha']
                and H(public)==self.first_for(self.a)[2] and ledger.outer_sha==H(server.terminal))
    def verified_same_attempt_times_access_and_readback(self,pre,server,ledger,r):
        return self.timing and r['receipt_utc']==self.when and ledger.access_matched and ledger.durable_readback
    def finish(self,parts,append):
        need(not (self.p/'closed').exists())
        first=(self.p/'first').read_bytes()
        pub=(self.p/'public').read_bytes()
        need(self.first_for(self.a)==('SUCCESS_LOCKED',self.a,H(pub)))
        raw=dict(parts,first=first,public=pub)
        need(set(raw)==set('first public done admin terminal intent child consume room'.split()))
        for k,b in parts.items():put(self.p/k,b)
        a,c,t,g,u,f,d,room=[obj(raw[k]) for k in 'intent child terminal consume admin first done room'.split()]
        for r in (g,u,f,d,room):need(r['attempt']==self.a and r['seed']==self.s)
        for k in ('public','admin','terminal','consume','first','intent','child'):need(d[k+'_sha']==H(raw[k]))
        need(d['status']=='PENDING' and u['status']=='MATCHED' and u['event']=='DEV_READ_RESERVED')
        need(u['binding_sha256']==self.ident['binding'])
        marker=('%s DEV_READ_RESERVED %d %d\n'%(u['binding_sha256'],self.s,u['time_ns'])).encode()
        need(H(marker)==u['marker_sha256'])
        need(g['intent_sha']==H(raw['intent']) and g['parent']==a['parent'] and g['ticket_sha']==self.ident['ticket_sha'])
        need(g['prelog_sha']==self.pre.digest and room['free_mib']==g['free_mib']>=7449)
        need(room['available']+room['credit']-94*2**30==room['net']>=room['required']==16*2**30)
        need(0<=room['credit']<=70*2**30)
        self.when=self.m.verify_binding.decode(pub)['receipt_utc']
        slot=calendar.timegm(time.strptime(self.when,'%Y-%m-%dT%H:%M:%SZ'))
        need(self.t['issued_s']<=a['utc_s']<=g['consumed_ns']//NSX<=c['utc_s']<self.t['expires_s'])
        need(a['utc_s']*NSX<=room['measured_ns']<=g['consumed_ns']<=u['time_ns']<=slot*NSX<=f['observed_ns']<=d['finished_ns'])
        need(c['utc_s']<=u['time_ns']//NSX and slot<=t['utc_s']<=d['finished_ns']//NSX)
        self.timing=True
        server=NS(authenticated=True,public_authenticated=True,public_sha=H(pub),public_attempt=self.a,public_seed=self.s,
                  **{k:raw[k] for k in ('intent','child','terminal')})
        ledger=NS(complete=True,conflict=False,access_matched=True,times_matched=True,durable_readback=True,
                  public_sha=H(pub),prelog_sha=self.pre.digest,outer_sha=H(server.terminal))
        result=self.m.caller241.close(self,self.pre,server,ledger,pub)
        need(result['status']=='ACCOUNTED_DECLARATION_ONLY')
        seal=self.m.verify_binding.decode(pub)['handoff_sha256']
        total=1+SEEDS.index(self.s)
        detail=(f'首成锁定。启动 1，确认开发访问 1，读取器 1 次，取窗 2915，未知 0，中断 0，重启 0，退出 0。'
                f'本批累计启动 {total}，确认访问 {total}，未知 0。归档仅核声明，封存引用 {seal}。'
                f'公开回执 {H(pub)}，外层 {H(server.terminal)}。')
        append(self.s,'outcome',self.pre.digest,obj(self.x.binding)['labels']['h5_sha256'],detail)
        need(read(self.p/'outcome.verified')['pre']==self.pre.digest)
        return put(self.p/'closed',enc(dict(seed=self.s,attempt=self.a,status=result['status'],ticket_sha=H(self.x.ticket),
                     terminal_sha=H(server.terminal),public_sha=H(pub),admin_sha=H(raw['admin']),previous=self.t['prior'][-1]['digest'] if total>1 else None)))
