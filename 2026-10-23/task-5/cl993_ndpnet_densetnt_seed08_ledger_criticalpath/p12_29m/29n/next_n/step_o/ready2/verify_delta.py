"""No data or control files. Inert byte comparison only. No transport or command execution."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from dataclasses import replace
import ast, sys, json
D=Path(__file__).resolve().parent
T=D.parents[5]
def software(when):
    pins=json.loads((D/'ready_sources.json').read_bytes())
    print(when,'source count observed',len(pins),'expected',19,flush=True)
    if len(pins)!=19:raise ValueError('inputs')
    for name,h in pins:
        actual=sha256((T/name).read_bytes()).hexdigest()
        print(when,Path(name).name,'observed',actual,'expected',h,flush=True)
        if actual!=h:raise ValueError('source')
software('before')
sys.path.insert(0,str(D))
import dense_ready as m
from fixture_o import ck,rejected
desk=m.desk
p=desk.p
j=m.j
e=m.e
t=1600000000000000000
G=1<<30
M=1<<20
s1=10**9
cell='DenseTNT'
extra=dict(frsize=4096,other_bytes=65536,other_inodes=1)
cost=m.increment(**extra)
def prior():
    receipt=j.wire(dict(state='SOFTWARE_READ_BACK',manifest='739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231',
        parent=[111,11],root=[111,12],t5=[111,13],files=56,directories=65,bytes=418877))+b'\n'
    a=m.bridge
    key=j.key(1,'P12_DT_INSTALL_29O01','software')
    issued=j.wire(dict(key=key,wrapper=j.BASE,request=j.PIN,release=a.ORDER,timeout=180))
    reg=j.wire(dict(key=key,order=a.ORDER,claims=a.PROOF,wrapper=j.BASE,request=j.PIN,
                    entry=a.ENTRY,host=j.HOST,timeout=180))
    fields={'request.txt':j.sha(b'example'),'meta.json':j.sha(b'meta'),
            'stdout.txt':j.sha(receipt),'stderr.txt':j.sha(b'')}
    row=dict(number=1,exit=0,start='2020-01-01T00:00:00+08:00',end='2020-01-01T00:00:01+08:00',fields=fields)
    keep=j.wire(dict(issued=j.sha(issued),outer=0,evidence=[row]))
    return dict(issued=issued,registration=reg,wait=b'{"outer":0}',retained=keep,receipt=receipt)

sample=dict(state='sample_only',version=1,start_ns=t-200,end_ns=t-100,usable_bytes=60*G,
            hard_headroom_bytes=64*G,host_bytes=100*G,quota_microcores=1000000,pid_headroom=4)
s=p.Supply('2'*64,'3'*64,sample,t+60*s1,60*G,(('7'*64,2*G,G),),1000000,4,(1,),
           64*M,64*M,50,True,True,True)
o=p.Offer(cell,s.generation,s.placement,'4'*64,1,4,cost['scratch'],cost['inodes'],t-1,
          t+s1,t+s1+e.WALL,p.ROLES[cell],p.PROOFS[cell],30*G,True,True,True)
def args(supply=s,offer=o):
    group=(offer,)
    alloc=p.prepare(supply,group,t)
    return dict(choice=(supply,group,alloc),echo=deepcopy(alloc[cell]),now_ns=t,
                python_pin='5'*64,grant='6'*64)
def deliver(a,approved):
    return m.render_for_holder(**a,prior=prior(),approved=approved,control_pin=j.sha(approved),**extra)
def other(supply=s,offer=o):
    a=args(supply,offer)
    return deliver(a,m.canonical(**a))
def tobytes(v):
    return json.dumps(v,separators=(',',':'),allow_nan=False,sort_keys=True).encode('ascii')
def positives(a):
    ck('cost all plus other',cost,dict(scratch=9*M+4096+65536,inodes=11))
    ck('nondivisor rounding',m.increment(frsize=6144,other_bytes=0,other_inodes=0),
        dict(scratch=9*171*6144+6144,inodes=10))
    ck('memory split',(e.FLOOR,e.INPUT_LIMIT,e.FLOOR+e.INPUT_LIMIT+e.DRAW+e.HEAP,e.SLACK,e.HOST),
       (16029416030,2224194978,30*G,2*G,8*G))
    expected=m.model()
    expected.update(interpreter='5'*64,grant='6'*64,cpu=1,generation='2'*64,admitted_ns=t-1,
                    expires_ns=t+s1+86400*s1)
    expected['resources'].update(available=60*G,commitments=[['7'*64,2*G,G]],cores=1000000,
        tasks=4,threads=4,scratch=9*M+4096+65536,inodes=11,free_inodes=50,free_bytes=64*M,quota=64*M)
    b=tobytes(expected)
    ck('exact original form with independent sample',m.canonical(**a)==b,True)
    ck('positive growth once',e.capacity(expected['resources']),G)
    ck('inclusive latest check',m.canonical(**{**a,'now_ns':t+s1})==b,True)
    result=deliver(a,b)
    payload=result.split(b'\nPACKAGE=(\n',1)[1].split(b'\nraise SystemExit(control_main(PACKAGE))',1)[0]
    table,sw,data,meta=(bytes.fromhex(x) for x in ast.literal_eval('('+payload.decode()))
    ck('issued sample only in inert control and metadata',
       (data==b,json.loads(meta)['row']==list(a['echo']['row']),result.count(b'\nexec '),
        result.count(b' --supervise '+j.sha(b).encode('ascii')+b'\n')),(True,True,1,1))
    ck('rounded sample control',m.rounded(len(b),4096),4096)
    print('FICTION control, command, inline body bytes',len(b),len(result),
           len(result.split(b"DT29O_CONTROL'\n",1)[1].split(b'\nDT29O_CONTROL\n',1)[0])+1)
    return b
def negatives(a,b):
    for k,v in [('cpu',True),('ref','8'*64)]:
        rejected('echo '+k,lambda:m.canonical(**{**a,'echo':{**a['echo'],k:v}}),'echo')
    rejected('startup late',lambda:m.canonical(**{**a,'now_ns':t+s1+1}),'expired')
    rejected('allocation ref changed behind echo',lambda:m.canonical(**{**a,'choice':(s,(replace(o,ref='8'*64),),a['choice'][2])}),'projection')
    rejected('different independent grant',lambda:deliver({**a,'grant':'9'*64},b),'approved-bytes')
    rejected('one missing inode',lambda:other(offer=replace(o,inodes=o.inodes-1)),'reserve')
    rejected('one short byte',lambda:other(offer=replace(o,scratch=o.scratch-1)),'reserve')
    rejected('control transient byte',lambda:other(supply=replace(s,free_bytes=o.scratch+4095)),'write-room')
    rejected('control transient inode',lambda:other(supply=replace(s,free_inodes=o.inodes)),'write-room')
def close_cases(a,b):
    h=j.sha(b)
    report=dict(terminal='ok',worker_exit=0,sample_misses=0,unmeasured=[],failed_stages=[],
        stages={k:dict(seconds=1.,status='ok',misses=0,tree_peak_rss_bytes=1024) for k in j.LABELS})
    wait=dict(exit=0,elapsed_ns=e.WALL,child_peak_kib=32*G//1024,user_s=1.0,system_s=0.5,lease=h)
    data=dict(start=dict(lease=h,generation=s.generation,pid=11,start=7),
              claim=dict(lease=h,generation=s.generation,pid=12,ppid=11),
              opened=dict(lease=h,roles=12,administrative=1,provider=0,extras=1),
              returned=dict(lease=h,pid=12,private=True),wait=wait,administrative=report)
    markers={k:tobytes(v) for k,v in data.items()}
    k=(cell,'control-supervise','DEMO',j.DOMAIN,2)
    proof=dict(expected=k,local=j.key(2,'DEMO','control-supervise'),wrapper_exit=0,parent_exit=0,
               row=a['echo']['row'],lease=h,generation=s.generation,markers=markers,
               stdout=markers['administrative']+b'\n',parent_pid=11,child_pid=12)
    flags,key=m.reconcile(**proof)
    ck('closed only on exact limits',(flags,key==k),(dict(elapsed_over=False,observed_rss_over=False),True))
    ck('success file block and inode inventory',
       (len(markers)+2,sum(m.rounded(len(v),4096) for v in (*markers.values(),b))+4096),(8,8*4096))
    print('FICTION success names and payload lengths',[(k,len(v)) for k,v in markers.items()])
    def call(**kw):return m.reconcile(**{**proof,**kw})
    def change(k,**kw):return call(markers={**markers,k:tobytes({**data[k],**kw})})
    for name,kw,over in [('elapsed',dict(elapsed_ns=e.WALL+1),(True,False)),
            ('child',dict(child_peak_kib=32*G//1024+1),(False,True)),
            ('both',dict(elapsed_ns=e.WALL+1,child_peak_kib=32*G//1024+1),(True,True))]:
        flags,key=change('wait',**kw)
        ck('retain '+name,(flags['elapsed_over'],flags['observed_rss_over'],key),(*over,None))
    for hold in ('failed','incomplete'):
        rejected('hold '+hold,lambda:call(markers={**markers,hold:b'{}'}),'held-or-missing')
    rejected('missing wait',lambda:call(markers={k:v for k,v in markers.items() if k!='wait'}),'held-or-missing')
    rejected('generation',lambda:call(generation='9'*64),'parent-link')
    rejected('other child',lambda:call(child_pid=13),'parent-link')
    rejected('counter type',lambda:change('opened',provider=False),'worker-link')
    rejected('mismatched stdout',lambda:call(stdout=proof['stdout']+b'\n'),'report-binding')
    rejected('different wait',lambda:change('wait',lease='9'*64),'dense-lease')
    rejected('worker failure',lambda:change('wait',exit=1),'exit')
    rejected('parent failure',lambda:call(parent_exit=1),'exit')
    rejected('wrapper unknown',lambda:call(wrapper_exit=None),'exit')
    rejected('other business attempt',lambda:call(expected=(*k[:2],'OTHER',*k[3:])),'index')
    rejected('installation serial reused',lambda:call(local={**proof['local'],'sequence':1}),'business-index')
if __name__=='__main__':
    a=args()
    b=positives(a)
    negatives(a,b)
    close_cases(a,b)
    software('after')
    print('DENSE PC DELTA PASS. No dispatch, file-backed ticket, marker read or wait.')
