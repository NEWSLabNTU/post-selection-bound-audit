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
bound={"admin27.py":"1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92","planted_admin.request":"5d4b7a8cc646222332bb84d362f989e0083fb22baf360a74bd13ae00295f0118","custody27.py":"d82469b3dd605d032a9bf82b481ed97a56fdaf3117f40509cf3f7e468668edf3","peer27.py":"6c4087b18b35ac079c0163a34a5cffb81057f2d1770952f0cfcd6867213c3864","office27.py":"bfc9af9bb39080f7e7039b61be924ba72114450268ac38bc2947400e45166919","records/lab27.py":"5bc75279ddaeee2151ce97bd274331f66e255ce7ec29bb45d42f494c33113b83","records/worker27.py":"ec76b3562d57bee2365077b2ad12aadd3659cb5e6c4d7bc4a3d81f8f700f0537","records/exit27.py":"8f3a8627f6d4d849c2b76e82e579f9dbad083aa2aab47ac66963bea2be9ec47b"}
import time,copy,subprocess
sys.path[0:0]=[str(home),str(rec)]
for key,pin in bound.items():ck(key+' before',sha((home/key).read_bytes()),pin)
from office27 import Office
from peer27 import deposit,wire,ROLES,SEEDS,collect,exclusive
from custody27 import CODE,j,parse,H
from lab27 import build,independent,tag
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
    p=subprocess.Popen([sys.executable,'-IB','-X','utf8',str(rec/'worker27.py'),which],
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
    if n:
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
for key,pin in bound.items():ck(key+' after',sha((home/key).read_bytes()),pin)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
