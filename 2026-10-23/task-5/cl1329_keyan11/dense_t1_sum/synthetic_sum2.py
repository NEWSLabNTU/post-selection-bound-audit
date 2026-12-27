"""Synthetic only (research 11, 2026-12-22). Derived from four_pc01/synthetic.py (a95865e6). Version 2: runs sumx2/receive_sum2/validate_sum2.
No station, real receipts, keys, locks, permissions or counters. The exact here-document Python of the rendered
request runs in memory against a fake Linux holding synthetic files built in the real producers' structures
(main_candidate_CL1318.py, items18.py, policies.py, projected.py, projection_sign_joint.py).
Every field the owner did not list carries a canary string that must never reach the output.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/synthetic_sum.py"""
import copy, hashlib, io, json, math, stat, sys
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace as NS

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
import sumx2 as f, receive_sum2 as pc, validate_sum2 as validate
CODE=(DIR/'sumx2.py').read_bytes()
CFG=f.sha(b'fake configuration')
RECEIPT=f.sha(b'fake receipt')
S=list(f.SEEDS)
CANARY='OUTSIDE_APPROVED_SCOPE'
B=[-1.0,2.0]
STATIC=pc.static_fields(f)
REJECTS=0
HOLDS=set()


def check(ok):
    if not ok:raise AssertionError('synthetic')


def view_rows(i,pooled,c_eval):
    v={'W3':{'status':'pending'}}
    for n,k in enumerate(f.FIELDS):
        point=c_eval if k=='C_eval' else float(i*10+n+1)/7
        v[k]=dict(point=point,A95=[point-1,point+1],undefined=0)
        if pooled and k.startswith('W'):v[k]['state']='B'
    for k in f.EXTRA:
        v[k+' minus C_eval']=dict(point=-0.75,A95=B,undefined=0)
    return v


def fake():
    gates=[dict(n=100+i,point=-0.5-i,low=-0.9-i,high=-0.1-i/10,**{'pass':True}) for i in range(3)]
    doc=dict(model='DenseTNT',gates=gates,n_passing=3,label='3 of three registered seeds pass',
             passing=list(map(int,S)),W3='pending',status='joint',scope=f.SCOPE,per_seed={},
             mean_of_ratios={'x':CANARY})
    fp={}
    for i,s in enumerate(S+['joint']):
        c_eval=-(0.1+i)/3
        group={'delta_mm':None} if i<3 else doc
        if i<3:doc['per_seed'][s]=group
        group['views']={'F0-29':view_rows(i,i==3,c_eval),'F0-36-weight6':view_rows(i+20,i==3,c_eval)}
        for k in f.FIELDS:
            key=s+'.'+k
            fp[key]=hashlib.sha256(('DenseTNT-CL1330-T1-a01|F0-29|mm|'+key+'|'+
                                     float(group['views']['F0-29'][k]['point']).hex()).encode('ascii')).hexdigest()
    doc['delta_mm']=0.0123
    raw=json.dumps(fp,sort_keys=True,separators=(',',':')).encode('ascii')
    check(len(raw)==1939)
    blobs={}
    receipts={}
    for i,s in enumerate(S):
        stat_cell=lambda m:dict(n=200,mean=m,ci95=[m-1,m+1],median=m/2,q25=m/4,q75=m*2,median_ci95=CANARY)
        summary={k:stat_cell(float(j+1)) for j,k in enumerate(f.STATS)}
        summary['H_nat']={'n':3}
        summary['H_over_E']=summary['label_x']=summary['resampling']=CANARY
        summary['top_5pct_H_share']=dict(n=200,top_scenarios=10,value=0.4,ci95=[0.3,0.5])
        def pol(n,acted,sel=True):
            x=dict(n=n,mean_mm=0.5,acted=acted,rate=acted/n,components_mm=CANARY,fits=CANARY,outer_folds=CANARY,
                   exploratory=CANARY)
            if sel:x['selected_mean_mm']=1.25
            return x
        first={k:pol(200,20+j) for j,k in enumerate(f.POLICIES)}
        first['R_swap']=dict(n=200,mean_mm=0.1,acted=150,rate=0.75)
        first['S0']=CANARY
        k7={k:dict(n=200,selected=30,all_mm={c:0.2 for c in f.K7COLS},selected_mm={c:1.2 for c in f.K7COLS})
            for k in f.K7}
        controls=dict(scope=CANARY,seed=int(s),n=200,n_eligible=150,training=CANARY,first=first,K1=CANARY,
                      K2={k:dict(n=200,mean_mm=0.3) for k in f.K2},K7=k7)
        seed=dict(model='DenseTNT',seed=int(s),census=CANARY,summary=summary,gate=gates[i],placebos=CANARY,
                  donor_sha=CANARY,projection=CANARY,controls=controls,profiles=CANARY,checked=1,
                  W3_status=CANARY,ordered_ids_sha256=CANARY,fold_sha=CANARY,bootstrap=CANARY,pwADE=CANARY,
                  probability_F1=CANARY,binding=CFG,scope='T1',rows=CANARY,components=CANARY)
        b=f.canon(seed)
        blobs['restricted/'+s+'/seed.json']=b
        receipts[s]=f.sha(b)
    blobs['restricted/restricted_summary.json']=f.canon(doc)
    site=dict(mean={'primary':{'L':0.71,'loss_hits':CANARY,'losses':CANARY,'K':0.64,'p':CANARY},'variants':CANARY},
              companion_mean=CANARY,intervals={'L':dict(valid=2000,na=0,interval=[0.6,0.8]),
                                               'K':dict(valid=2000,na=0,interval=[0.5,0.7]),'p':CANARY},
              K_seed_range=CANARY,tier=CANARY,reading_text='On the WOMD evaluation set, the DenseTNT architecture '
              'gave mean loss-side sign agreement that is synthetic (L = 0.71).',sentence_B_clause='is synthetic',
              seed_qualifier=CANARY,qualifier_text=CANARY,label=None,reason=None,suppressed=[],windows_aligned=True)
    projection=dict(analysis=CANARY,status='complete',gates=CANARY,passing=list(map(int,S)),n_passing=3,
                    analysis_status=CANARY,site=site,disclosure=CANARY,final_list_sha256=CANARY,bindings=CANARY,
                    seeds={s:dict(point=CANARY,companion=CANARY,intervals=CANARY,suppressed=[],donor_sequence=CANARY,
                                  status='interpreted',support=dict(primary_L=40+i,primary_Kp=45+i,gain=CANARY))
                           for i,s in enumerate(S)})
    doc.update(receipts=receipts,extension=dict(pairs=CANARY,missing_pairs=[],ordinary=CANARY,reference_seed=CANARY,
               m_mm=CANARY,passing=list(map(int,S)),label=None,projection=projection))
    blobs['restricted/joint.json']=f.canon(doc)
    blobs['restricted/'+S[0]+'/actions.jsonl']=CANARY.encode()
    return raw,blobs


RAW,BLOBS=fake()
FP=f.sha(RAW)
with patch.object(pc,'FP',FP):
    SCRIPT,BIND=pc.render(f,CODE,RAW,FP,CFG,RECEIPT)
J='restricted/joint.json'
R='restricted/restricted_summary.json'


class FakeLinux:
    O_DIRECTORY=1
    O_NOFOLLOW=2
    O_RDONLY=4
    O_CLOEXEC=8
    O_NONBLOCK=16
    def __init__(self,blobs,wrong=None):
        self.blobs=blobs
        self.files=[]
        self.handles={}
        self.wrong=wrong
    def getuid(self):return 1000090
    geteuid=getuid
    def open(self,name,flags,*,dir_fd=None):
        check(flags & self.O_NOFOLLOW)
        path='/' if dir_fd is None else self.handles[dir_fd].rstrip('/')+'/'+name
        if flags & self.O_DIRECTORY:
            check(any((f.ROOT+'/'+n).startswith(path.rstrip('/')+'/') for n in self.blobs))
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
        if self.wrong=='type' and isfile:mode=stat.S_IFLNK|0o600
        if self.wrong=='mode' and not isfile:mode=stat.S_IFDIR|0o755
        return NS(st_uid=0 if self.wrong=='owner' and isfile else 1000090,
                  st_mode=mode,st_nlink=2 if self.wrong=='link' else 1,st_size=len(self.blobs.get(key,b'')),
                  st_dev=1,st_ino=list(self.blobs).index(key)+1 if isfile else 0,st_mtime_ns=1,st_ctime_ns=1)
    def fstat(self,fd):return self.info(self.handles[fd])
    def lstat(self,name,*,dir_fd):
        path=self.handles[dir_fd]+'/'+name
        if self.wrong=='missing' and name=='seed.json':raise FileNotFoundError()
        return self.info(path)
    def fdopen(self,fd,mode):
        return io.BytesIO(self.blobs[self.handles[fd][len(f.ROOT)+1:]])


def run(blobs,wrong=None,script=SCRIPT,host='newslab-server-241'):
    # Execute the exact here-document in memory. No interpreter subprocess or host call.
    code=script.split(b"<<'PY'\n",1)[1].rsplit(b'\nPY\n',1)[0]
    mock=FakeLinux(blobs,wrong)
    stream=io.BytesIO()
    modules={'pwd':NS(getpwuid=lambda uid:NS(pw_name='thsxw')),
             'socket':NS(gethostname=lambda:host),
             'os':mock,'sys':NS(flags=sys.flags,dont_write_bytecode=sys.dont_write_bytecode,float_info=sys.float_info,
                                stdout=NS(buffer=stream))}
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
        check(mock.files==list(f.ALLOWED))
    check('restricted/'+S[0]+'/actions.jsonl' not in mock.files)
    return rc,so


def verify(blobs):
    rc,so=run(blobs)
    check(rc==0)
    return json.loads(pc.verify(f,validate,so,BIND))['groups']


def denied(blobs,field,wrong=None,host='newslab-server-241'):
    global REJECTS
    rc,so=run(blobs,wrong,host=host)
    check(rc==1 and so==('HOLD '+field+'\n').encode() and field in STATIC)
    HOLDS.add(field)
    REJECTS+=1


def mutate(key,fn,blobs=None):
    blobs=dict(BLOBS if blobs is None else blobs)
    v=json.loads(blobs[key])
    fn(v)
    blobs[key]=f.canon(v)
    return blobs


def reseal(blobs,s):
    # Recompute the joint receipt for a changed seed file, so the later identity checks are reached.
    return mutate(J,lambda x:x['receipts'].update({s:f.sha(blobs['restricted/'+s+'/seed.json'])}),blobs)


def reject(fn,*args):
    global REJECTS
    try:fn(*args)
    except Exception:REJECTS+=1
    else:raise AssertionError('accepted')


def group(x,s):
    return x if s=='joint' else x['per_seed'][s]


def checks():
    a=verify(BLOBS)
    rs=a['restricted_summary']
    check([g['seed'] for g in rs['gates']]==S and rs['gates'][1]==dict(seed=S[1],point=-1.5,low=-1.9,high=-0.2,passed=True))
    check(rs['delta_mm']==0.0123)
    for s in f.GROUPS:
        w=rs['weight6'][s]
        check(set(w)==set(f.ROWS) and w['W3']=={'status':'pending'})
        check((w['W1']['state']=='B')==(s=='joint') and w['C|F0 minus C_eval']==dict(point=-0.75,A95=B,undefined=0,state=None))
        src=group(json.loads(BLOBS[R]),s)['views']
        check(float(w['C_eval']['point']).hex()==float(src['F0-29']['C_eval']['point']).hex())
    for s in S:
        sm=a['summary'][s]
        check(sm['H_nat']=={'n':3} and sm['E']==dict(n=200,mean=1.0,ci95=[0.0,2.0],median=0.5,q25=0.25,q75=2.0))
        check(sm['top_5pct_H_share']==dict(n=200,top_scenarios=10,value=0.4,ci95=[0.3,0.5]))
        c=a['controls'][s]
        check(c['first']['R_swap']==dict(n=200,mean=0.1,acted=150,rate=0.75,selected_mean=None))
        check(c['first']['G_rank']==dict(n=200,mean=0.5,acted=26,rate=0.13,selected_mean=1.25))
        check(c['K2']['order_max']==dict(n=200,mean=0.3) and c['K7']['S']['selected']==30)
    p=a['projection']
    check(p['status']=='complete' and p['L']==dict(point=0.71,band=dict(band=[0.6,0.8],valid=2000,na=0)))
    check(p['support'][S[2]]==dict(L=42,K=47) and p['sentence_B_clause']=='is synthetic')
    # property: F0-29 points equal to the main table at full precision (24 cells x 2 files), adjacent float fails
    for path in (J,R):
        for s in f.GROUPS:
            for k in f.FIELDS:
                def bump(x,s=s,k=k):
                    c=group(x,s)['views']['F0-29'][k]
                    c.update(point=math.nextafter(c['point'],math.inf))
                denied(mutate(path,bump),s+'.'+k)
        for val in (True,None,'1'):
            denied(mutate(path,lambda x:x['views']['F0-29']['C_eval'].update(point=val)),'joint.C_eval')
        denied(mutate(path,lambda x:x.update(scope='E9')),'identity')
        denied(mutate(path,lambda x:x.update(passing=[20261006,20261008])),'passing')
        bad=dict(BLOBS)
        bad[path]=b'{"model":"DenseTNT",'+bad[path][1:]
        denied(bad,'joint' if path==J else 'restricted_summary')
        # property: the two C_eval (F0-29 and F0-36-weight6) equal at full precision, adjacent float fails
        for s in f.GROUPS:
            def bump6(x,s=s):
                c=group(x,s)['views'][f.VIEW]['C_eval']
                c.update(point=math.nextafter(c['point'],-math.inf))
            denied(mutate(path,bump6),s+'.C_eval.'+f.VIEW)
            denied(mutate(path,lambda x,s=s:group(x,s)['views'][f.VIEW]['C_eval'].update(point=-0.0
                   if group(x,s)['views']['F0-29']['C_eval']['point']==0.0 else 0.0)),s+'.C_eval.'+f.VIEW)
        denied(mutate(path,lambda x:x['views'][f.VIEW].update({'new row':{'point':1.0,'A95':B,'undefined':0}})),
               'joint.'+f.VIEW)
        denied(mutate(path,lambda x:x['views'][f.VIEW].pop('W2')),'joint.'+f.VIEW)
        denied(mutate(path,lambda x:x['views'][f.VIEW]['W1'].update(state='Z')),'joint.'+f.VIEW+'.W1')
        denied(mutate(path,lambda x:x['per_seed'][S[0]]['views'][f.VIEW]['W1'].update(state='A')),
               S[0]+'.'+f.VIEW)
        denied(mutate(path,lambda x:x['views'][f.VIEW]['N6'].update(undefined=3)),'joint.'+f.VIEW+'.N6')
        denied(mutate(path,lambda x:x['views'][f.VIEW]['W3'].update(status='other')),'joint.'+f.VIEW+'.W3')
    # the same-origin summaries must agree on every extracted F0-36-weight6 row, the gates and delta_mm
    denied(mutate(J,lambda x:x['per_seed'][S[1]]['views'][f.VIEW]['N6'].update(point=9.0)),S[1]+'.'+f.VIEW)
    denied(mutate(J,lambda x:x['gates'][0].update(point=-0.25)),'gates')
    denied(mutate(J,lambda x:x.update(delta_mm=0.5)),'delta_mm')
    denied(mutate(R,lambda x:x.pop('delta_mm')),'delta_mm')
    for i,s in enumerate(S):
        key='restricted/'+s+'/seed.json'
        denied(mutate(J,lambda x:x['receipts'].update({s:'1'*64})),s+'.seed_sha256')
        denied(mutate(key,lambda x:x.update(model='other')),s+'.seed_sha256')
        for change in (lambda x:x.update(binding='2'*64),lambda x:x.update(scope='E9'),lambda x:x.update(seed=1),
                       lambda x:x['gate'].update(**{'pass':False})):
            denied(reseal(mutate(key,change),s),s+'.identity')
        denied(reseal(mutate(key,lambda x:x['gate'].update(point=0.25)),s),'gates.'+s)
        denied(reseal(mutate(key,lambda x:x['summary']['E'].pop('q25')),s),s+'.summary.E')
        denied(reseal(mutate(key,lambda x:x['summary']['H'].update(n=4)),s),s+'.summary.H')
        denied(reseal(mutate(key,lambda x:x['summary']['top_5pct_H_share'].update(extra=1)),s),
               s+'.summary.top_5pct_H_share')
        denied(reseal(mutate(key,lambda x:x['controls']['first']['H_cv'].update(acted=201)),s),s+'.controls.first.H_cv')
        denied(reseal(mutate(key,lambda x:x['controls']['first']['P_del'].update(rate=1.5)),s),
               s+'.controls.first.P_del')
        denied(reseal(mutate(key,lambda x:x['controls']['K2'].update(extra={'n':1,'mean_mm':0.})),s),s+'.controls.K2')
        denied(reseal(mutate(key,lambda x:x['controls']['K7']['S']['all_mm'].pop('JD-JO')),s),s+'.controls.K7.S')
        denied(reseal(mutate(key,lambda x:x['controls'].pop('first')),s),s+'.controls')
    # small cells kept as they are, missing items left empty
    small=reseal(mutate('restricted/'+S[0]+'/seed.json',lambda x:(x['summary'].update(Hdel={'n':0}),
                 x['summary'].pop('model_minus_CV'),x['controls']['first'].pop('G_direct_forced'),
                 x['controls']['first']['H_cv'].update(mean_mm=None,selected_mean_mm=None))),S[0])
    b=verify(small)
    check(b['summary'][S[0]]['Hdel']=={'n':0} and b['summary'][S[0]]['model_minus_CV'] is None)
    check(b['controls'][S[0]]['first']['G_direct_forced'] is None and b['controls'][S[0]]['first']['H_cv']['mean'] is None)
    # projection: incomplete gives the status only; suppressed interval and non-interpreted seed kept as such
    for st in ('failed',):
        c=verify(mutate(J,lambda x:x['extension']['projection'].update(status=st,site=CANARY)))
        check(c['projection']=={'status':st})
    denied(mutate(J,lambda x:x['extension']['projection'].update(status='Failed: secret text')),'projection.status')
    d=verify(mutate(J,lambda x:(x['extension']['projection']['site']['intervals'].update(
        K={'valid':None,'na':None,'interval':None,'suppressed_small_cell':True}),
        x['extension']['projection']['seeds'][S[1]].update(status='failed',support=CANARY))))
    check(d['projection']['K']['band']=={'suppressed':True} and d['projection']['support'][S[1]] is None)
    denied(mutate(J,lambda x:x['extension']['projection']['site']['intervals']['L'].update(interval=[0.9,0.1])),
           'projection.site.intervals.L')
    denied(mutate(J,lambda x:x['extension']['projection']['site'].update(sentence_B_clause=7)),'projection.site.sentence')
    # host and file checks
    for error,field in [('owner','file'),('type','file'),('mode','directory'),('missing','schema'),('link','file')]:
        denied(BLOBS,field,error)
    denied(BLOBS,'host',host='other-host')
    reject(f.points,RAW+b'\n',FP)
    reject(f.points,RAW,f.sha(b'other'))
    # the PC return check refuses keys, rows and types outside the contract
    for path,value in ((('summary',S[0],'E','median_ci95'),[1,2]),(('controls',S[1],'first','H_cv','components'),1),
                       (('projection','tier'),'x'),(('restricted_summary','weight6','joint','N6','raw'),1)):
        other=copy.deepcopy(a)
        node=other
        for k in path[:-1]:node=node[k]
        node[path[-1]]=value
        reject(validate.accepted,other)
    for bad in (True,'secret',[2],{'raw':1}):
        other=copy.deepcopy(a)
        other['restricted_summary']['weight6']['joint']['M1 minus C_eval']['point']=bad
        reject(validate.accepted,other)
    reject(pc.verify,f,validate,run(BLOBS)[1],CFG)
    reject(pc.verify,f,validate,b'SUMX '+b'{}'+b'\n',BIND)
    reject(pc.verify,f,validate,b'FOUR '+run(BLOBS)[1][5:],BIND)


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
        blobs=mutate(R,lambda v:v['views']['F0-29']['N6'].update(point=1.5)) if scenario=='mismatch' else BLOBS
        rc,so=run(blobs,script=input)
        if scenario=='extra':so+=b'extra\n'
        return NS(returncode=rc,stdout=so,stderr=b'bad' if scenario=='stderr' else b'')
    with ExitStack() as stack:
        def fake_checked(path,h):
            if path==pc.HERE/'sumx2.py':
                check(h==f.sha(CODE))
                return CODE
            if path.name=='DENSE_FOUR_POINTS24_01.json':
                check(h==FP)
                return RAW
            check(path.name in ('ORDER_OWNER_DENSE_T1_SUM_20261222.md','exit_log.py','ssh_log.py'))
            return b'unused synthetic stub'
        def fake_load(path,name,h):
            check(h=={'sumx2':pc.CODE,'sumx_validate':pc.CHECK,'sumx_acl':pc.ACL}[name])
            return {'sumx2':f,'sumx_validate':validate,'sumx_acl':Owner()}[name]
        for key,val in dict(EVENT=MemPath(fs,'EVENT'),LOG=MemPath(fs,'LOG'),checked=fake_checked,load=fake_load,
                            FP=FP,CODE=f.sha(CODE),configuration=lambda _:CFG,RECEIPT=RECEIPT,
                            os=NS(fsync=lambda _:None,path=NS(lexists=lambda x:x.name in fs)),
                            subprocess=NS(run=fake_ssh,TimeoutExpired=pc.subprocess.TimeoutExpired)).items():
            stack.enter_context(patch.object(pc,key,val))
        def call():return pc.custody(f,validate,Owner(),SCRIPT,BIND)
        if scenario=='entry':
            flags=dict.fromkeys(pc.FLAGS,True)
            def enter(g,digest=f.sha(SCRIPT)):
                return pc.receive_once(request_sha256=digest,preconditions=g)
            for missing in flags:
                check(enter(dict(flags,**{missing:False}))=={'hold':'custody'})
            check(enter(dict(flags,extra=True))=={'hold':'custody'})
            check(enter(flags,f.sha(b'other request'))=={'hold':'custody'})
            check('EVENT' not in fs and not calls)
            check(pc.offline()['request_sha256']==f.sha(SCRIPT))
            check(enter(flags)['accepted']==f.sha(fs['EVENT/sumx.json']))
            check(enter(flags)=={'hold':'custody'} and len(calls)==1)
            check(pc.offline()=={'hold':'offline'})
            return
        if scenario=='ok':
            info=call()
            check(info['accepted']==f.sha(fs['EVENT/sumx.json']) and info['binding']==BIND)
            check(fs['LOG/0001_10.4.42.241/stdout.txt']==b'SUMX '+fs['EVENT/sumx.json']+b'\n')
        elif scenario=='mismatch':
            check(call()['hold']=='joint.N6')
        else:reject(call)
        reject(call)
    check(('EVENT/sumx.json' in fs)==(scenario=='ok'))
    check(len(calls)==int(scenario!='wrong_acl'))


if __name__=='__main__':
    checks()
    for case in ('ok','extra','mismatch','timeout','io','stderr','wrong_acl','entry'):
        handoff(case)
    print('SYNTHETIC ONLY | summary export sumx %s | validator %s | receive %s'%(f.sha(CODE),pc.CHECK,
          hashlib.sha256((DIR/'receive_sum2.py').read_bytes()).hexdigest()))
    print('rejected=%d distinct hold fields=%d (all in the receive static list)'%(REJECTS,len(HOLDS)))
    print('5 virtual files read in the allowed order; actions.jsonl present but never opened; no canary in any output')
    print('24 x 2 adjacent F0-29 mismatches and 4 x 2 x 2 C_eval(F0-36-weight6) mismatches all held')
    print('mock custody ok/extra/mismatch/timeout/io/stderr/wrong_acl and the duplicate stop after each PASS')
    print('mock receive_once: %d precondition failures and a wrong request digest held before the lock, '
          '1 acceptance, duplicate blocked'%len(pc.FLAGS))
    print('RESULT: PASS')
