from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    from types import ModuleType
    from pathlib import PurePosixPath
    from copy import deepcopy
    plan=pair(W/'PLAN_KEEP_G.md',sys.argv[2],sys.argv[3])
    eq('approved test identity',sys.argv[1] in plan,True)
    j=ModuleType('join_g')
    raw=pin(W/'join_g.py','016e1417d984b5bca95908a04e423964056b83d809009be9ba783960e46fe8b0')
    exec(compile(raw,'join_g.py','exec',dont_inherit=True),vars(j))
    data=j.sources(T,log)
    selected=j.roles(data)
    eq('sources',tuple(x['source'] for x in selected),('APPROVED_SAME_BUILD_LOCK','ORIGINAL_WHEEL'))
    eq('release coverage',len(selected[1]['value']['native']),20)
    def enc(v):return (json.dumps(v,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()
    def toy(s):return sha(('fiction only '+s).encode())
    def pc(i):
        f,p=j.FILES['C'+str(i)]
        m=ModuleType('pc_unit_'+str(i))
        m.__file__=f
        exec(compile(data[i],f,'exec',dont_inherit=True),vars(m))
        return m
    def reject(name,call,reason):
        try: call()
        except ValueError as e: got=str(e)
        except FileExistsError: got='exclusive'
        else: got='accepted'
        eq(name,got,reason)
    route=pc(870)
    outputs={}
    for step,ids in j.ROUTES.items():
        ki,wi,li,ci,ai,oi,si,mi,bi,ti,ii=ids
        code='06' if ki==5016 else '07'
        ready=j.project(step,data,selected)
        L=pc(li)
        slot=ready['slot']
        # Windows models only the original POSIX path and process boundary.
        folder=PurePosixPath(slot['control'])
        L.CONTROL=folder
        L.BUNDLE=PurePosixPath(slot['bundle'])
        L.ENTRY=str(L.BUNDLE/'scoring_entries.py')
        L.REQUEST=str(folder/'request.json')
        B,E,orig,sw,mon=(pc(i) for i in (ci,ai,oi,si,mi))
        eq(code+' control',L.SCOPE,B.SCOPE)
        eq(code+' source references',L.LOCKS,slot['pins'])
        eq(code+' software reference bytes',B.encode(json.loads(ready['bundle'])),ready['bundle'])
        ref=json.loads(ready['reference'])
        eq(code+' references missing',sorted(k for k,v in ref['documents'].items() if v is None),
           ['deployment','imports','wayformer'])
        eq(code+' independent worker pin',json.loads(ready['worker'])['keeper_pin'],sha(data[ki]))
        eq(code+' pending request/spec/issue only',sorted(set(re.findall('@[A-Z_]+@',json.loads(ready['worker'])['worker_template']))),['@ISSUE@','@REQUEST_SHA@','@SPEC_SHA@'])
        eq(code+' worker not issued',json.loads(ready['worker'])['worker_sha256'],None)
        eq(code+' independent software rows',(len(ref['runtime']['modules']),len(ref['native'])),(21,21))
        eq(code+' scope and binder',json.loads(ready['bundle']),{k:ref[k] for k in ('scope','alias','runtime','native')})
        # In-memory administrative examples only. No shell, real grant, ticket or business file.
        def prepare(bad=None):
            tok=toy('attempt '+code)
            seed=L.SCOPE['seed']
            issued_docs=dict(ready['documents'],deployment=b'test-deployment',imports=b'test-imports',
                             wayformer=b'test-peer')
            binding=sha(ready['bundle'])
            r=deepcopy(ref)
            r.update(deployment=binding,imports=dict(binding=binding,reviewed_before_entry=True,
                     scope=route.ROLE),documents={k:sha(v) for k,v in issued_docs.items()},
                     peer=dict(host='fixture.invalid',versions=dict(python='fixture',numpy='fixture',h5py='fixture')))
            payload=enc(r)
            edition=json.loads(data[7696])
            files={**edition['core'],**edition['companion'],'cl149_gate':r['runtime']['modules']['cl149_gate']}
            review=enc(dict(host=route.HOST,scope=route.ROLE,step=step,seed=seed,attempt=tok,
                       release=route.PUB,files=files,installation=sha(data[952]),static8=route.STATIC8,
                       gate_reviewed=True,imports_reviewed_before_entry=True,other_dependencies_covered_by_original_runner=True))
            site=route.site(sw,data[7696],data[7697],data[952],sha(data[952]),review,sha(review),step=step,attempt=tok)
            prev=[]
            if code=='07':
                for number,old in enumerate(('01_s06_f3','02_s06_score'),1):
                    prev.append(dict(step=old,seed=20261006,reconciled=True,station=number,
                        **{x:toy(old+x) for x in ('issue_pin','request','start','worker','reference','site','desk_receipt')}))
                if bad=='prior': prev[0]['reconciled']=False
                if bad=='sequence':prev[1]['station']=1
                if bad=='reused':prev[1]['issue_pin']=tok
            a=dict(scope=L.SCOPE,issue_pin=tok,owner_pin=toy('owner'),desk_pin=toy('desk'),keeper_pin=sha(data[ki]),
                 request=toy('request '+step),reference=sha(payload),site=sha(site),station=len(prev)+1,prior=prev)
            if bad=='owner': a['owner_pin']=None
            admission=enc(a)
            issue=sha(admission)
            members={'fixture_%02d'%v:toy(str(v)) for v in range(23)}
            members['scoring_entries.py']=L.ENTRY_PIN
            spec=enc(dict(control=str(folder),bundle=slot['bundle'],mode='f3',split='dev',step=step,
                 seed=seed,issue=issue,request=a['request'],manifest=L.MANIFEST,formal={'sha256':toy('formal')},
                 expected_runtime=r['runtime'],members=members))
            worker=json.loads(ready['worker'])['worker_template'].replace('@ISSUE@',issue).replace(
                '@SPEC_SHA@',sha(spec)).replace('@REQUEST_SHA@',a['request']).encode()
            start=enc(dict(schema='launcher-pre-entry-v1',issue=issue,step=step,seed=seed,
                  mode='f3',request=a['request'],worker=sha(worker),spec=sha(spec),formal=toy('formal'),
                  bundle=slot['bundle'],manifest=L.MANIFEST,
                  members=[dict(relative=k,expected=v,actual=v) for k,v in sorted(members.items())],
                  runtime=r['runtime'],launcher_pid=21,probe_pid=22,time_ns=1))
            ticket=dict(keeper_pin=sha(data[ki]),step=step,pid=23,parent=21,start=sha(start))
            if bad=='keeper':ticket['keeper_pin']=toy('other')
            if bad=='start':ticket['start']=toy('other')
            if bad=='worker':worker+=b' '
            store={'custody/admission.json':admission,'custody/reference.json':payload,'worker.sh':worker,
                   'start.spec.json':spec,'attempt/START.json':start,'RELEASE_4.json':data[7696],
                   slot['inputs_template']:data[bi],'custody/'+slot['worker_template']:data[wi]}
            k=pc(ki)
            for names,rows in ((k.INPUTS,ready['inputs']),(k.DOCS,issued_docs),
                               (k.PROJECTIONS,dict(ready['proof'],site=site))):
                for key,name in names.items():store['custody/'+name]=rows[key]
            if bad=='proof':store['custody/PYTHON_30G.json']+=b' '
            if bad=='doc':store['custody/imports.doc']+=b' '
            if bad=='taken':store['attempt/KEEPER_CLAIM.json']=b'occupied'
            k.CONTROL=folder
            k._process=lambda t:None
            k._read=store.__getitem__
            def put_once(name,buf):
                key='attempt/'+name
                if key in store:raise FileExistsError(name)
                store[key]=buf
                return store[key]
            k._save=put_once
            return k,store,ticket,a
        def run_case(bad=None):
            k,fs,t,a=prepare(bad)
            grant,checked,admin,listener=L.connect(t,(B,E,None,orig,sw,mon,route),k,raw=fs.__getitem__)
            issued=L.bind(t,grant,checked,fs.__getitem__,enc)
            tok=a['issue_pin']
            if bad=='double':return k.checkout(t)
            result=dict(attempt=tok,seed=L.SCOPE['seed'],authorization=False)
            e=dict(kind='ENTRY_BEFORE_CLI_29O',pid=t['pid'],parent=t['parent'],authorization=False,
                   attempt=issued,env_pin=checked['env_pin'],history='UNVERIFIED',versions=ref['runtime']['versions'])
            entry=enc(e)
            rec=enc(dict(kind='CL131_A_29Q4_COMPANION',result=result,entry=sha(entry),authorization=False,
                         site=a['site'],reference=a['reference'],release=route.PUB))
            ctx=enc(dict(e,software_q4=dict(witness=result,projections=checked['independent'],
                       original_record_sha256=sha(entry)),software_q6=dict(companion_sha256=sha(rec))))
            if bad=='early':return k.confirm(t,tok,sha(entry))
            if bad=='pair':rec+=b' '
            if bad=='pid':t['pid']+=1
            out=listener.keep_companion(rec,ctx)
            if out!=(rec,ctx):raise AssertionError('retained')
            fs['attempt/ENTRY.json']=entry
            if bad=='entry':fs['attempt/ENTRY.json']+=b' '
            if bad=='changed':fs['attempt/KEEPER_CONTEXT.json']+=b' '
            ack=k.confirm(t,tok,sha(entry))
            if bad=='twice':return k.confirm(t,tok,sha(entry))
            return (ack==(tok,sha(entry)),[p for p in fs if p.startswith('attempt/KEEPER_')],
                    checked['authorization'],checked['comparison']['host'])
        eq(code+' positive real connect and bind, fixture holder and process',run_case(),
           (True,['attempt/KEEPER_'+s+'.json' for s in ('CLAIM','RECORD','CONTEXT','CONFIRM')],False,False))
        variants=dict(owner='admission pins',keeper='admission scope',start='start digest',
                     worker='approved worker',proof='proof python',doc='document binding',taken='exclusive',
                     double='checkout used',early='callback order',pair='companion binding',pid='callback identity',
                     entry='durable entry',changed='retained pair',twice='callback order')
        if code=='07':variants.update(prior='prior receipt',sequence='prior sequence',reused='prior identity')
        for fault,why in variants.items():
            reject(code+' reject '+fault,lambda:run_case(fault),why)
        # Local new empty attempt leaf. Same physical filename must fail closed on a second write.
        unit=pc(ki)
        unit.CONTROL=Z/('fixture_'+code)
        (unit.CONTROL/'attempt').mkdir(parents=True)
        eq(code+' file echo',unit._save('toy.txt',b'only toy'),b'only toy')
        reject(code+' disk occupied',lambda:unit._save('toy.txt',b'changed'),'exclusive')
        eq(code+' original bytes',unit._read('attempt/toy.txt'),b'only toy')
        for what,stem in [('worker','WORKER'),('reference','REFERENCE'),('bundle','BUNDLE')]:
            outpath=Z/(stem+'_'+code+'G.in.json')
            put(outpath,ready[what])
            log('OUTPUT',outpath.name,sha(ready[what]))
        outputs[code]=sha(ready['bundle'])
        log('SUMMARY',step,'keeper',sha(data[ki]),'bundle',sha(ready['bundle']),
            'positive 1 negative',len(variants),'plus disk pair; software and administrative double only')
    eq('separate references',outputs['06']!=outputs['07'],True)
    for i in (5016,5017,994,995,996,997,870,5000):
        f,digest=j.FILES['C'+str(i)]
        eq('after C'+str(i),sha((T/f).read_bytes()),digest)
    eq('join source after',sha((W/'join_g.py').read_bytes()),sha(raw))
    log('SCOPE no real issuer, lease, site, startup, grant or business bytes. No arm, enter, or scoring call. Output references unissued.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
