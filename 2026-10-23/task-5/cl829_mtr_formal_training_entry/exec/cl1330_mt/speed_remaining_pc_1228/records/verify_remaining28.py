from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
bound={'admin27.py': '1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92', 'planted_admin.request': '5d4b7a8cc646222332bb84d362f989e0083fb22baf360a74bd13ae00295f0118', 'records/exit27.py': '8f3a8627f6d4d849c2b76e82e579f9dbad083aa2aab47ac66963bea2be9ec47b', 'reduce_remaining28.py': 'c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5', 'route28.py': '7648664b1b2b6ccf3c96968beadd0d89e031e2f9f7c6491d5aaebe23226f33ed', 'custody28.py': '7deb979f16d0dc71e79026e59c5919255facd6f3d7a122bf3aef9e33609e1f4f', 'peer28.py': '64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d', 'office28.py': 'c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7', 'records/lab28.py': '07ef8ab71d9b33a1f7fcad708352f37282bb85a4d578800be816b3be2a60d2da', 'records/worker28.py': '22f390dd3d58291abaae0e53bc5314865d3906802421b5d73d779155cf834306'}
import time,copy,subprocess,traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
sys.path[0:0]=[str(home),str(rec)]
for key,pin in bound.items():ck(key+' before',sha((home/key).read_bytes()),pin)
from office28 import Office
from peer28 import deposit,wire,ROLES,SEEDS,collect,exclusive
from custody28 import CODE,j,parse,H
from lab28 import build,independent,tag,hand_control
from admin27 import project
req=(home/'planted_admin.request').read_bytes()
ck('request first token',req.split()[0],b'nvidia-smi')
ck('embedded projector verbatim',(home/'admin27.py').read_bytes() in req,True)
ck('request LF',b'\r' in req,False)
compile(req.split(b"'MTR_ADMIN_ONLY'\n",1)[1].rsplit(b'\nMTR_ADMIN_ONLY',1)[0],'<admin-candidate>','exec')
ck('request bytes pin',H(req),bound['planted_admin.request'])
lease,papers,ref=build(rec/'lab_files',CODE)
base=rec/'lab_custody'
base.mkdir()
deposit(rec/'issuer.json',wire(dict(lease=lease,roles=papers,main=ref)))
def run(which):
    t=tag('id/'+which)
    a=dict(lease,ticket=t)
    seen=[]
    def role(r):
        seen.append(r)
        if r=='main-reference':return ref
        b,loc=copy.deepcopy(papers[r])
        if which=='missing':
            loc['20261006'].pop('F_product')
        elif which=='moved':
            loc['20261006']['F_product']['folder']=loc['20261006']['F_statistics']['folder']
        return b,loc
    def meters():
        # Synthetic local budget. PC worker reports its actual traced allocation peak at exit.
        return dict(free=2**32,promised=2**28,budget=2**29,peak=0)
    now=time.time()
    status=dict(ticket=t,begin=now-1,end=now+3600,revoked=False,sole=True,memory=meters(),disk=meters())
    office=Office(base,a,lambda ticket:status,role,independent)
    p=subprocess.Popen([sys.executable,'-IB','-X','utf8',str(rec/'worker28.py'),which],
          stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
          env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1'))
    data=None
    log=rec/(which+'_rpc.bin')
    with log.open('xb') as logf:
        while True:
            line=p.stdout.readline()
            if not line:break
            logf.write(line)
            logf.flush()
            op,*args=parse(line)
            if op=='end':
                data=args[0].encode()
                break
            if op=='lease':
                outlease=office.claim(*args)
                if which=='revoked':status['revoked']=True
                answer=[outlease,status]
            elif op=='identity':answer=office.open_role(*args)
            elif op=='main':answer=office.primary(*args)
            elif op=='review':
                raw=args[3].encode()
                ck(which+' no direct row in batch '+str(args[1]),'donor' in parse(raw),False)
                say(which,'review',args[1],'summary',H(raw),'checkpoint',args[2]['review_pin'])
                receipt=office.verify(*args[:3],raw)
                ck(which+' verified binding and full independent numerical selection '+str(args[1]),
                   receipt,(t,ROLES[args[1]],args[2]['review_pin'],'accepted'))
                answer=list(receipt)
                if which=='wrong' and args[1]==1:
                    answer[2]=tag('blank alternate')
            else:raise RuntimeError('protocol')
            logf.write(wire(answer)+b'\n')
            logf.flush()
            p.stdin.write(wire(answer)+b'\n')
            p.stdin.flush()
    p.stdin.close()
    tail=p.stdout.read()
    err=p.stderr.read()
    rc=p.wait()
    say(which,'true exit',rc,'tail bytes',len(tail),'err',repr(err))
    ck(which+' stdout terminated',data is not None and tail==b'',True)
    w=parse((rec/(which+'_worker.json')).read_bytes())
    status['memory']['peak']=w['peak']
    status['disk']['peak']=len(data)+len(err)+log.stat().st_size
    say(which,'peak traced bytes',w['peak'],'PC synthetic status',status)
    meta=dict(rc=rc,ticket=t,out=H(data),err=H(err),completed=True,peak_recorded=True,peak_bytes=w['peak'])
    try:
        adopted=office.close(rc,data,err,meta)
    except ValueError as exc:
        adopted=str(exc)
    ok=which=='whole'
    ck(which+' real exit',rc,0 if ok else 9)
    ck(which+' empty stderr',err,b'')
    ck(which+' adoption',adopted,H(data) if ok else 'exit')
    ck(which+' accepted receipt',(office.place/'accepted.json').is_file(),ok)
    ck(which+' retained streams and meta',
       [H((office.place/f).read_bytes()) for f in ('stdout.bin','stderr.bin','meta.json')],
       [H(data),H(err),H(wire(meta))])
    stat={'missing':'missing-position','moved':'ownership','revoked':'revoked','whole':'aggregate',
          'wrong':dict(status='STOP',role='blank',phase='confirmation')}[which]
    ck(which+' result',w['status'],stat)
    reqs={'whole':list(ROLES)+['main-reference'],'wrong':list(ROLES[:2]),'revoked':[]}.get(which,['planted'])
    ck(which+' identity and reference order',seen,reqs)
    n={'whole':66,'wrong':57}.get(which,0)
    ck(which+' record and source count',len(w['items']),n)
    ck(which+' distinct reads',len(set(x[1] for x in w['items'])),n)
    ck(which+' administrative reads',len(w['admin']),{'whole':33,'wrong':18,'revoked':0}.get(which,9))
    ck(which+' accepted digests',w['accepted'],office.peer.done[:3 if ok else 1 if which=='wrong' else 0])
    ck(which+' retired direct functions',w['direct'],[])
    if n:
        # Keep true donor gates only for the shared formal fallback, never for single speed.
        stats=[fields for name,fields in w['columns'] if name=='F_statistics' and len(fields)>1]
        flags=[fields for name,fields in w['columns'] if name=='F_acted' and len(fields)>1]
        core=['C|F0','CG|F0','S|F0','N6|F0']
        allarms=core[:3]+['Sdonor|F0']+core[3:]
        ck(which+' statistics projection',stats,[['baseline']+core+['S_choice']]*2+
           ([['baseline']+allarms+['S_choice','Sdonor_choice']]*3 if ok else []))
        ck(which+' gate projection',flags,[core+['replaceable']]*2+
           ([allarms+['replaceable']]*3 if ok else []))
        keys=[row[0] for row in w['items']]
        ck(which+' manifest reads',keys.count(['speed','INPUT']),1)
        ck(which+' packet reads',sum(z[0]=='speed' and z[1]!='INPUT' for z in keys),50)
        expected=[]
        for role0 in reqs:
            if role0=='main-reference':continue
            seeds=SEEDS if role0=='formal' else SEEDS[:1]
            expected.extend([[role0,i,'F_acted'] for i in seeds])
            for i in seeds:expected.extend([[role0,i,'F_statistics'],[role0,i,'F_product']])
        ck(which+' sealed records in order',[z for z in keys if z[0]!='speed'],expected)
    if ok:
        ck('no direct row in aggregate','donor' in parse(data),False)
        ck('positive independent confirmations',len(office.peer.done),3)
        ck('positive seed handoffs',len(parse(data)['fallback']['table']['seeds']),3)
        ck('distinct fold totals',sum(len(v['fold_totals']) for v in parse(data)['fallback']['table']['seeds'].values()),15)
        ck('same restricted primary confirmed',office.has_ref,True)
        try:exclusive(base,t)
        except FileExistsError:repeat='already-claimed'
        else:repeat='unexpected'
        ck('repeat ticket',repeat,'already-claimed')
        # Same summary, real nonzero end, in an independent retention directory, no new claim.
        x=subprocess.run([sys.executable,'-IB',str(rec/'exit27.py')],input=data,capture_output=True)
        other=rec/'counterexample'/t
        other.mkdir(parents=True)
        ck('altered real return',x.returncode,11)
        ck('otherwise identical streams',(H(x.stdout),x.stderr),(H(data),err))
        try:rejected=collect(other,t,x.returncode,x.stdout,x.stderr,office.peer,lambda _:None,dict(meta,rc=x.returncode))
        except ValueError as exc:rejected=str(exc)
        ck('summary despite exit 11',rejected,'exit')
        ck('failure retained without acceptance',[(other/p).is_file() for p in
                     ('stdout.bin','stderr.bin','meta.json','accepted.json')],[True,True,True,False])
    say('end',which,'id',t,'stream digest',H(data),'log',H(log.read_bytes()))
for name in ('missing','moved','wrong','whole','revoked'):
    run(name)
# Separate interface-only synthetic pair. A single shared stage spelling is changed.
def interface(stage):
    seed=20261006
    root0='/pc/interface'
    folders=[root0+'/records_20261006'+stage]
    receipts={a:tag(a) for a in ['F','F_statistics','F_product','F_acted']}
    c=wire(dict(folders=folders,rc=0,err='',out='seed 20261006, 50 windows, gate passed\nF ACCEPTED, C accepted\n'))
    h=wire(dict(seed=seed,release=tag('r'),handed=dict(seed=seed,index=tag('i'),receipts=receipts),
                open=[],differs=[],closed='by the process of the read',acceptance=0,judged='none',folders=folders))
    try:value=project(c,h,seed,root0,50,H(c))['location']
    except ValueError as e:value=str(e)
    return value
ck('interface canonical stage',interface('/stage_01'),'single-scope')
ck('interface duplicate separator',interface('//stage_01'),'stage')
# Hand comparisons only. These are new local constant examples, no custody read or draw.
from fractions import Fraction
for r0,total in zip(ROLES,[(13,),(10,),(11,12,13)]):
    orig=hand_control(r0,'control','example')['expected']
    new=independent(r0,'control','example')['expected']
    ck(r0+' remaining hand entries exactly preserved',wire(new)==wire({k:v for k,v in orig.items() if k!='donor'}),True)
    ck(r0+' direct control supports',sorted(orig['donor']),['all','own'])
    for sup in ('all','own'):
        den=len(total)*50
        st=Fraction(sum(total)*50,den)
        dt=Fraction(12*den,den)
        diff=Fraction(sum((x-12)*50 for x in total),den)
        ck(r0+' '+sup+' exact two-arm identity',diff,st-dt)
        pt=float(diff)
        ck(r0+' '+sup+' original hand control',orig['donor'][sup],
           dict(paired=dict(point=pt,n=50,A95=[pt,pt],missing=None),S_mm=float(st),Sdonor_mm=float(dt),
                independent_S='not_evidenced',independent_Sdonor='not_evidenced'))
for key,pin in bound.items():ck(key+' after',sha((home/key).read_bytes()),pin)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
