"""Synthetic only. No station, real receipts, keys, locks, permissions or counters."""
import copy, hashlib, io, json, math, stat, sys, types
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace as NS

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
import four as f, receive as pc, validate
CODE=(DIR/'four.py').read_bytes()
CFG=f.sha(b'fake configuration')
RECEIPT='e88774da'+'0'*56  # dummy full digest for entry-shape simulation only
S=['20261006','20261007','20261008']
KEYS=['C_eval','N6','S','W1','W2','W4']
CANARY='OUTSIDE_APPROVED_SCOPE'
B=[-1.0,2.0]


def check(ok):
    if not ok:raise AssertionError('synthetic')


def row(t,item,d,kind='scenario-equal mean',v=0.25):
    return dict(table=t,item=item,direction=d,stat=kind,value=v,n_scenes=12,n_na_scenes=0,note=CANARY)


def pair(a,b):
    r=[row(1,'Spearman of H_w between seeds, '+part,'both',
           'Spearman (average ranks, scene-equal, one computation)') for part in
           ['replaceable windows (L_w >= 1) [main]','all windows']]
    r.extend([row(2,'within-window Spearman of D_w(.) over the 31*L_w swaps','both'),
              row(2,'excluded scenes (fewer than two cells or exact constant on either side)','both','count',2),
              row(4,'1: replaceable windows whose oracle swaps are the same action (both non-abstain)','both','windows',4),
              row(4,'1: replaceable windows where both seeds abstain','both','windows',1)])
    z=[]
    for x,y in [(a,b),(b,a)]:
        d=x+' -> '+y
        r.append(dict(row(3,'oracle-action transfer: scenario-equal mean of D^(dst)_w(a*_src), all windows (zero extension)',d),
                      primary95_low=-2.,primary95_high=2.,nominal9875_low=-3.,nominal9875_high=4.))
        r.append(row(3,'H-bar of the destination seed',d))
        r.append(row(3,'ratio: transfer mean / H-bar of the destination seed',d,'ratio of means'))
        for k,v in zip(['>m','within','<-m'],[6,4,2]):
            r.append(row(4,'2: transfer gain class '+k+' (m = 0.25; within = [-m, m])',d,'windows',v))
        for item in ['table mean mu_dst','swap-out term alpha_dst(o*)','swap-in term beta_dst(i*)',
                     'interaction residual e_dst(o*, i*)','L_w = 1 column D_dst(a*_src)']:
            z.append(row(2,item,d,v=CANARY if item.startswith(('table','L_w')) else -0.5))
        for k in ('max','min','median','q75','q25'):
            r.append(row(4,'2: transfer gain window distribution (a*_src not abstain)',d,k,CANARY))
    return dict(source=int(a),target=int(b),cl168=dict(tables=r[::-1]),
                cl176=dict(tables=z),item11=CANARY)


def fake():
    doc=dict(model='DenseTNT',scope=f.SCOPE,status='joint',passing=list(map(int,S)),n_passing=3,
             gates=[{'pass':True} for s in S],per_seed={},mean_of_ratios={})
    fp={}
    for i,s in enumerate(S+['joint']):
        group={} if i<3 else doc
        if i<3:doc['per_seed'][s]=group
        view={}
        group['views']={'F0-29':view,'F0-36-weight6':CANARY}
        for n,k in enumerate(KEYS[::-1]):
            key=s+'.'+k
            value=float(i*10+n+1) if n else -0.
            view[k]=dict(point=value,A95=B,undefined=0)
            fp[key]=hashlib.sha256(('DenseTNT-CL1330-T1-a01|F0-29|mm|'+key+'|'+
                                     float(value).hex()).encode('ascii')).hexdigest()
        for k in ['C|F0','CG|F0','Sdonor|F0','N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6-1se','M1','M2']:
            view[k+' minus C_eval']={'point':-0.75,'A95':B,'undefined':0}
        view['W3']=view['extra minus C_eval']=CANARY
    raw=json.dumps(fp,sort_keys=True,separators=(',',':')).encode('ascii')
    blobs={}
    receipts={}
    for s in S:
        seed=dict(seed=int(s),binding=CFG,model='DenseTNT',scope='T1',gate={'pass':True},
                  placebos={},summary={},controls=CANARY,census=CANARY,projection=CANARY)
        for k in (*f.PL,*f.HE):
            doc['mean_of_ratios'][k]=dict(point=.4,band=B,undefined=0)
            if k in f.PL:
                seed['placebos'][k]=dict(point=.2,support=[12,12],empty_pool=0,state='defined',
                                         interval=B,undefined_draws=0,other=CANARY)
            else:
                seed['summary'][k]=dict(n=12,value=.3,ci95=B)
        b=f.canon(seed)
        blobs['restricted/'+s+'/seed.json']=b
        receipts[s]=f.sha(b)
        blobs['reader-journal/closed-'+s]=f.canon(dict(stage='closed-'+s,body=f.sha(b),
            attempt=f.ATTEMPT,config=CFG,grant=f.READER,previous=CANARY))
    blobs['restricted/restricted_summary.json']=f.canon(doc)
    doc.update(receipts=receipts,extension=dict(passing=list(map(int,S)),reference_seed=int(S[1]),m_mm=.25,
         missing_pairs=[],pairs={a+'-'+b:pair(a,b) for a,b in f.PAIRS},projection=CANARY,
         ordinary={s:{'T':dict(point=.4,A98=B),**{'Q_'+x:dict(point=.3) for x in S if x!=s}} for s in S}))
    blobs['restricted/joint.json']=f.canon(doc)
    return raw,blobs


RAW,BLOBS=fake()
FP=f.sha(RAW)
SCRIPT,BIND=pc.render(f,CODE,RAW,FP,CFG,RECEIPT)
J='restricted/joint.json'
R='restricted/restricted_summary.json'
P='20261006-20261007'
FR='20261006>20261007'
REJECTS=0


class FakeLinux:
    O_DIRECTORY=1
    O_NOFOLLOW=2
    O_RDONLY=4
    O_CLOEXEC=8
    O_NONBLOCK=16
    def __init__(self,blobs,wrong=None):
        self.blobs=blobs
        self.files=[]
        self.done=[]
        self.handles={}
        self.wrong=wrong
    def getuid(self):return 1000090
    geteuid=getuid
    def open(self,name,flags,*,dir_fd=None):
        check(flags & self.O_NOFOLLOW)
        path='/' if dir_fd is None else self.handles[dir_fd].rstrip('/')+'/'+name
        if flags & self.O_DIRECTORY:
            check(not path.endswith('.done') and any((f.ROOT+'/'+n).startswith(path.rstrip('/')+'/') for n in self.blobs))
        else:
            check(path.startswith(f.ROOT+'/'))
            n=path[len(f.ROOT)+1:]
            check(n in self.blobs and n not in self.files)
            self.files.append(n)
        fd=len(self.handles)+1
        self.handles[fd]=path
        return fd
    def close(self,fd):pass
    def info(self,path):
        key=path[len(f.ROOT)+1:]
        isfile=key in self.blobs
        mode=stat.S_IFREG|0o600 if isfile else stat.S_IFDIR|0o700
        if self.wrong=='type' and key.endswith('.done'):mode=stat.S_IFLNK|0o700
        return NS(st_uid=0 if self.wrong=='owner' and key.endswith('.done') else 1000090,
                  st_mode=mode,st_nlink=2 if self.wrong=='link' else 1,st_size=len(self.blobs.get(key,b'')),
                  st_dev=1,st_ino=list(self.blobs).index(key)+1 if isfile else 0,st_mtime_ns=1,st_ctime_ns=1)
    def fstat(self,fd):return self.info(self.handles[fd])
    def lstat(self,name,*,dir_fd):
        path=self.handles[dir_fd]+'/'+name
        if name.endswith('.done'):
            self.done.append(name)
            if self.wrong=='missing':raise FileNotFoundError()
        return self.info(path)
    def fdopen(self,fd,mode):
        return io.BytesIO(self.blobs[self.handles[fd][len(f.ROOT)+1:]])


def run(blobs,wrong=None,script=SCRIPT):
    # Execute exact here-document in memory. No interpreter subprocess or host call.
    code=script.split(b"<<'PY'\n",1)[1].rsplit(b'\nPY\n',1)[0]
    mock=FakeLinux(blobs,wrong)
    stream=io.BytesIO()
    modules={'pwd':NS(getpwuid=lambda uid:NS(pw_name='thsxw')),
             'socket':NS(gethostname=lambda:'newslab-server-241'),
             'os':mock,'sys':NS(flags=sys.flags,dont_write_bytecode=sys.dont_write_bytecode,float_info=sys.float_info,stdout=NS(buffer=stream))}
    import builtins
    def local(name,*args,**kw):
        if name in modules:return modules[name]
        return builtins.__import__(name,*args,**kw)
    env={'__builtins__':dict(vars(builtins),__import__=local)}
    try: exec(compile(code,'synthetic_only','exec'),env)
    except SystemExit as e:rc=e.code
    else:raise AssertionError
    so=stream.getvalue()
    check(CANARY.encode() not in so)
    if rc==0:
        check(mock.files==list(f.ALLOWED) and mock.done==['closed-'+s+'.done' for s in S])
    return rc,so


def verify(blobs):
    rc,so=run(blobs)
    check(rc==0)
    return json.loads(pc.verify(f,validate,so,BIND))['groups']


def denied(blobs,field,wrong=None):
    global REJECTS
    rc,so=run(blobs,wrong)
    check(rc==1 and so==('HOLD '+field+'\n').encode())
    REJECTS+=1


def mutate(key,fn):
    blobs=dict(BLOBS)
    v=json.loads(blobs[key])
    fn(v)
    blobs[key]=f.canon(v)
    return blobs


def reject(fn,*args):
    global REJECTS
    try:fn(*args)
    except Exception:REJECTS+=1
    else:raise AssertionError('accepted')


def checks():
    a=verify(BLOBS)
    check(all(len(group)==13 and all(group.values()) for group in a['arms'].values()))
    check(all(len(group)==8 and all(group.values()) for group in a['ratios'].values()))
    check(len(a['transfer']['directions'])==6 and len(a['diagnostics']['shared'])==3)
    for d in a['transfer']['directions'].values():
        check(d==dict(mean=dict(value=.25,P95=[-2.,2.],P9875=[-3.,4.]),H=.25,ratio=.25))
    for g in a['diagnostics']['shared'].values():
        check(g==dict(rank_replaceable=.25,rank_all=.25,rank_within=.25,excluded=2,same=4,both_abstain=1))
    for d in a['diagnostics']['directions'].values():
        check(d=={'out':-.5,'in':-.5,'interaction':-.5,'win':6,'tie':4,'loss':2})
    check(all(t==dict(point=.4,A98=B) for t in a['transfer']['T'].values()))
    for path in (J,R):
        for s in f.GROUPS:
            for k in KEYS:
                def cell(x):
                    return (x if s=='joint' else x['per_seed'][s])['views']['F0-29'][k]
                denied(mutate(path,lambda x:cell(x).update(point=math.nextafter(cell(x)['point'],math.inf))),s+'.'+k)
        for val in (True,False,None,'1'):
            denied(mutate(path,lambda x:x['views']['F0-29']['C_eval'].update(point=val)),'joint.C_eval')
        denied(mutate(path,lambda x:x.update(scope='E9')),'identity')
        denied(mutate(path,lambda x:x.update(passing=[20261006,20261008])),'passing')
        denied(mutate(path,lambda x:x['views']['F0-29']['W4'].update(point=0.)),'joint.W4')
        denied(mutate(path,lambda x:x['views']['F0-29'].pop('W1')),'joint.W1')
        bad=dict(BLOBS)
        bad[path]=b'{"model":"DenseTNT",'+bad[path][1:]
        denied(bad,'joint' if path==J else 'restricted_summary')
    for k in S:
        key='reader-journal/closed-'+k
        for name in ('stage','body','attempt','config','grant'):
            denied(mutate(key,lambda x:x.update({name:'other'})),'closed-'+k)
        denied(mutate(J,lambda x:x['receipts'].update({k:'0'*64})),k+'.seed_sha256')
        denied(mutate('restricted/'+k+'/seed.json',lambda x:x.update(model='other')),k+'.seed_sha256')
    for error,field in [('owner','directory'),('type','directory'),('missing','schema'),('link','file')]:
        denied(BLOBS,field,error)
    def rows(x):return x['extension']['pairs'][P]['cl168']['tables']
    def duplicate(x):rows(x).append(next(r for r in rows(x) if r['item'].startswith('oracle-action')))
    denied(mutate(J,duplicate),'mean')
    def suppress(x):
        r=next(r for r in rows(x) if r['item'].startswith('oracle-action') and r['direction'].startswith(S[0]))
        r.update(n_scenes=4,value=CANARY,suppressed_small_cell=True)
    check(verify(mutate(J,suppress))['transfer']['directions'][FR]['mean']=={'suppressed':True})
    def incomplete(x):
        x['extension']['missing_pairs']=[P]
        del x['extension']['pairs'][P]
    miss=verify(mutate(J,incomplete))['transfer']
    check(miss['missing_pairs']==[P] and len(miss['directions'])==4 and
          miss['T'][S[0]] is miss['T'][S[1]] is None and miss['T'][S[2]] is not None)
    def one(x):del x['extension']['ordinary'][S[1]]['Q_'+S[0]]
    check(verify(mutate(J,one))['transfer']['T'][S[1]] is None)
    def badband(x):x['views']['F0-29']['W1'].update(undefined=1)
    denied(mutate(J,badband),'W1')
    empty=dict(BLOBS)
    for path in (R,J):
        z=json.loads(empty[path])
        z['views']['F0-29']['W1'].update(undefined=1,A95=None)
        empty[path]=f.canon(z)
    check(verify(empty)['arms']['joint']['S|F0']['A95'] is None)
    reject(f.points,RAW+b'\n',FP)
    reject(f.points,RAW,f.sha(b'other'))
    broken=json.loads(RAW)
    broken['20261009.N6']=broken.pop('20261008.N6')
    reject(f.points,f.canon(broken),f.sha(f.canon(broken)))
    for key in ('actions','min','median','recording','components','private','quantiles','source'):
        other=copy.deepcopy(a)
        other['diagnostics']['directions'][FR][key]=1
        reject(validate.accepted,other)
    for bad in (True,'secret',[2],{'raw':1}):
        other=copy.deepcopy(a)
        other['arms']['joint']['M1']['point']=bad
        reject(validate.accepted,other)
    reject(pc.verify,f,validate,run(BLOBS)[1],CFG)
    reject(pc.verify,f,validate,b'FOUR '+b'{}'+b'\n',BIND)


class MemPath:
    parent=Path('synthetic_only')
    def __init__(self,fs,name):
        self.fs,self.name=fs,name
    def __truediv__(self,s):
        return MemPath(self.fs,self.name+'/'+s)
    def iterdir(self):
        check(self.name=='LOG')
        return ()
    def read_bytes(self):return self.fs[self.name]
    def open(self,mode,**kw):
        parent=self.name.rsplit('/',1)[0]
        check(self.fs[parent]=='owner' or self.name=='LOG/index.jsonl')
        check(mode in ('xb','a') and (mode=='a' or self.name not in self.fs))
        outer=self
        class Handle(io.BytesIO if mode=='xb' else io.StringIO):
            def fileno(self):return 0
            def close(self):
                if not self.closed:outer.fs[outer.name]=self.getvalue()
                super().close()
        return Handle()


def handoff(scenario):
    # No local marker/file creation, actual host or use of a real ssh_log number.
    fs={'LOG':'root','LOG/index.jsonl':''}
    calls=[]
    class Owner:
        def identity(self):pass
        def hold(self,path):check(path.name=='LOG')
        def existing(self,path,folder):check(path.name=='LOG/index.jsonl')
        def protect(self,path,fresh):
            check(fresh and path.name not in fs)
            fs[path.name]='owner'
        def private(self,path,folder):
            check(path.name in fs)
            if scenario=='wrong_acl' and path.name=='EVENT/request.sh':
                raise RuntimeError('synthetic acl')
    def fake_ssh(cmd,input,capture_output,timeout):
        check(cmd[-2]=='thsxw@10.4.42.241' and input==SCRIPT and capture_output and timeout==160)
        check(fs['EVENT/sent']==f.sha(input).encode())
        calls.append(1)
        if scenario=='timeout':raise pc.subprocess.TimeoutExpired('sim',1)
        if scenario=='io':raise OSError()
        if scenario=='mismatch':
            blobs=mutate(R,lambda v:v['views']['F0-29']['N6'].update(point=1.5))
        else:blobs=BLOBS
        rc,so=run(blobs,script=input)
        if scenario=='extra':so+=b'extra\n'
        return NS(returncode=rc,stdout=so,stderr=b'bad' if scenario=='stderr' else b'')
    with ExitStack() as stack:
        def fake_read(path,h):
            if path==pc.HERE/'four.py':
                check(h==f.sha(CODE))
                return CODE
            if path.name=='DENSE_FOUR_POINTS24_01.json':
                check(h==FP)
                return RAW
            check(path.name in ('OWNER_DENSE_FOUR_20261222.json','DENSE_SUPPLEMENT_SCOPE_20261222_r3.md',
                                'DENSE_FOUR_AUTH_REFERENCE_20261222_r4.md','CLAIMS_DENSE_FOUR_AUTH_REFERENCE_20261222_r4.txt',
                                'exit_log.py','ssh_log.py'))
            return b'unused synthetic stub'
        def fake_load(path,name,h):
            check(h=={'four':pc.CODE,'four_validate':pc.CHECK,'four_acl':pc.ACL}[name])
            return {'four':f,'four_validate':validate,'four_acl':Owner()}[name]
        for key,val in dict(EVENT=MemPath(fs,'EVENT'),LOG=MemPath(fs,'LOG'),
                checked=fake_read,load=fake_load,FP=FP,
                os=NS(fsync=lambda _:None,path=NS(lexists=lambda x:x.name in fs)),
                subprocess=NS(run=fake_ssh,TimeoutExpired=pc.subprocess.TimeoutExpired)).items():
            stack.enter_context(patch.object(pc,key,val))
        def call():return pc.custody(f,validate,Owner(),SCRIPT,BIND)
        if scenario=='entry':
            flags=dict.fromkeys(('original_custodian','exclusive241','unused','no_inflight','no_revocation',
                'exits_zero','all_closed','primary8','supplement33','points_authenticated','current_dispatch'),True)
            def enter(g):
                return pc.receive_once(config=CFG,receipt='e88774da'+'0'*56,preconditions=g)
            for missing in flags:
                check(enter(dict(flags,**{missing:False}))=={'hold':'custody'})
            check('EVENT' not in fs and not calls)
            check(enter(flags)['accepted']==f.sha(fs['EVENT/four.json']))
            check(enter(flags)=={'hold':'custody'} and len(calls)==1)
            return
        if scenario=='ok':
            info=call()
            check(info['accepted']==f.sha(fs['EVENT/four.json']) and info['binding']==BIND)
            check(fs['LOG/0001_10.4.42.241/stdout.txt']==b'FOUR '+fs['EVENT/four.json']+b'\n')
        elif scenario=='mismatch':
            check(call()=={'hold':'joint.N6'})
        else:reject(call)
        reject(call)
    check(('EVENT/four.json' in fs)==(scenario=='ok'))
    check(len(calls)==int(scenario!='wrong_acl'))


if __name__=='__main__':
    checks()
    for case in ('ok','extra','mismatch','timeout','io','stderr','wrong_acl','entry'):
        handoff(case)
    print('SYNTHETIC ONLY | four groups | 24 x 2 adjacent mismatches | rejected=%d'%REJECTS)
    print('8 unique virtual files, 3 virtual marker lstats, 6 directions, 3 T, 13 arms x 4')
    print('mock custody ok/extra/mismatch/timeout/io/stderr/wrong_acl and all duplicate stops PASS')
    print('Mock receive_once: 11 precondition failures before claim, 1 synthetic acceptance, duplicate blocked')
    print('No station, real fingerprint, real receipt, ACL change, registration or issued request.')
