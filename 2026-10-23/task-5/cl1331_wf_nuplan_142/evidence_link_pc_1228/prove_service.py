"""Test just the new pre-install and readback surfaces with invented bytes.
No entry from the previous test runner. Only explicitly named local pure source.
"""
import ast,contextlib,json,os,pickle,subprocess,sys,time,traceback,tracemalloc
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
from dataclasses import replace,asdict
from hashlib import sha256
import numpy as np

D=Path(__file__).resolve().parent
T5=D.parents[1]
F=D/'records/pc_bytes'
READER=D/'toy_read.py'
RH='d88b33a1597c37c611050128cb2ba8b10c52b624ebb453e79ed12c7c0a5c6736'
SH='054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b'
SAMPLE='988e1e4f21558b590ca29d49a65b7328121e42dc5a90a26d899e317cfcb01a41'
VH='4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8'
sha=lambda b:sha256(b).hexdigest()


def eq(title,a,b):
    print(title,'observed',a,'expected',b,flush=True)
    if a!=b:
        raise AssertionError(title)


def pin(f,h):
    data=f.read_bytes()
    eq(f.name,sha(data),h)
    return data


def module(n,src=None):
    if n in sys.modules:
        raise AssertionError('unexpected module '+n)
    x=sys.modules[n]=ModuleType(n)
    pkg,_,key=n.rpartition('.')
    if pkg:
        setattr(sys.modules[pkg],key,x)
    if src is None:
        x.__path__=[]
    else:
        path,raw=src
        x.__package__=pkg
        x.__file__=str(path)
        exec(compile(raw,str(path),'exec'),x.__dict__)
    return x


def load():
    f=D/'service_link.py'
    a=module('local_service_link',(f,pin(f,SH)))
    pin(READER,RH)
    raw=pin(D/'VERSIONS.json',VH)
    files={n:(T5/x['path'],pin(T5/x['path'],x['sha256'])) for n,x in json.loads(raw).items()}
    eq('loaded map',len(files),23)
    lib=NS()
    for name in ('wf','wf.r2','wf.secondary22','wf.cosine22'):
        module(name)
    for name in ('wf.r2.day_bands','wf.r2.stat_inference','wf.r2.postlabel_analysis',
                 'wf.secondary22.secondary_r2','wf.cosine22.bands','after','choice','post','link',
                 'sections','joint','cal2','flow','core','join','six','daily3','transfer_join',
                 'cosine_join','three','wire','final','parent'):
        label=name if '.' in name else 'local_'+name
        setattr(lib,name.split('.')[-1],module(label,files[name]))
    lib.transfer,lib.cosine=lib.transfer_join,lib.cosine_join
    actual=tuple(sorted((n,sha(b)) for n,(_,b) in files.items()))
    eq('prior group plus parent',actual==a.version_pairs(raw),True)
    return a,lib,raw,actual


def inputs():
    # Reuse only the constructor prefix of C3024. No host, P7, pushes,
    # tests or old writer from it. The new caller installs these itself.
    f=D.parent/'pc_parent_1228/sample.py'
    tree=ast.parse(pin(f,SAMPLE))
    fn,=[node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=='make']
    cut,=[i for i,n in enumerate(fn.body) if isinstance(n,ast.ClassDef) and n.name=='Prior']
    fn.body=fn.body[:cut]+[ast.Return(value=ast.parse('main,scope,day_bytes,primary,predictions',mode='eval').body)]
    ns={}
    exec(compile(ast.fix_missing_locations(tree),str(f),'exec'),ns)
    return ns['make'](L,L.parent,[])


def serial(b):
    return json.dumps(asdict(b),sort_keys=True,separators=(',',':')).encode('ascii')


def exclusive(path,body):
    with path.open('xb') as handle:
        size=handle.write(body)
        handle.flush()
        os.fsync(handle.fileno())
    if size!=len(body) or path.stat().st_size!=size:
        raise RuntimeError('partial toy submission')
    return size


def observe(binding,slot):
    # Separate fresh interpreter, fixed script, only a fixed role name.
    # No submission receipt, location, payload, digest or inherited handles.
    p=subprocess.run([sys.executable,'-IBS','-X','utf8',str(READER),slot],
                     stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                     close_fds=True,timeout=30,check=False)
    eq('reader exit '+slot,(p.returncode,p.stderr),(0,b''))
    metadata,body=p.stdout.split(b'\n',1)
    z=json.loads(metadata)
    eq('different child '+slot,z['identity']!=os.getpid(),True)
    eq('child measured '+slot,(z['length'],z['digest']==sha(body)),(len(body),True))
    item=z['binding']
    for name in ('software','external','systems'):
        item[name]=tuple(map(tuple,item[name]))
    seen=A.Binding(**item)
    eq('offline catalog '+slot, seen==binding, True)
    print('PC reader',slot,'PID',z['identity'],'parent PID',os.getpid(),
          'traced peak B',z['trace_peak'],'child stderr B',len(p.stderr),flush=True)
    return seen,z['kind'],z['ref'],z['digest'],body


def run_case(change):
    print('BEGIN',change,flush=True)
    m,scope,day,primary,pred=inputs()
    forced_order=tuple((s,sha(json.dumps(['toy-ledger',s],separators=(',',':')).encode()))
                       for s in (20261006,20261007,20261008))
    independent=A.Binding(A.DOMAIN,scope.batch,scope.generation,scope.package_sha,
              scope.key_sha,scope.day_sha,forced_order,A.version_pairs(versions),
              tuple((n,'pc-only-'+n) for n in A.EXTERNAL),'toy-put','toy-read')
    observed=replace(independent,software=actual,
        systems=tuple((p['system'],p['ledger_sha']) for p in m.packages.values()))
    if change=='revision':
        observed=replace(observed,software=actual[:-1]+((actual[-1][0],'other'),))
    if change=='member':
        m.packages[20261007]['ledger_sha']='changed-only-here'
    events,reads,writes,live,closed=[],[],{},[],[]
    legacy={}
    keep=NS()

    def valid(b,stage):
        live.append(stage)
        return b is independent and not closed and not (change=='generation' and stage=='handoff')

    def close():
        closed.append('released')
        events.append('released')

    def enter(sc):
        if sc is not scope or events:
            raise AssertionError('entry')
        events.append('entered')
        return NS(binding=independent,valid=valid,release=close)

    class P7:
        def __init__(self, packs, adapter):
            self.count=0
            events.append('p7')
        def __call__(self,s,i,k,metric,why):
            self.count+=1
        def finish(self):
            if self.count!=3*m.n:
                raise AssertionError('metric coverage')

    class Host:
        def __init__(self,blob,pin,packs,*,comparison,actual,roster,exposure_bytes,exposure_sha,
                     exposure,p7_module,same_pass,isolation,core,report):
            if blob is not day or pin!=scope.day_sha or packs is not m.packages or roster is not scope.roster:
                raise AssertionError('wrong constructor binding')
            self.main,self.spent,self.s3=m,False,NS()
            keep.cap=p7_module
            if change=='late':
                m.next=1
            self.take=p7_module.P7(packs,None)
        def push(self,key,predictions,y,ok,*,mask30,reason):
            if m.next==0:
                events.append('first')
            for s,(t,_,top) in predictions.items():
                xx=t[np.arange(len(top)),top].astype(np.float64)
                loss=1000.*np.linalg.norm(xx-y,axis=2).mean(axis=1)
                q=L.post.frozen(np.repeat(loss[:,None],3,axis=1))
                self.take(s,m.next,key,q,reason)
            m.next+=1
        def finish(self):
            if self.spent or m.next!=m.n:
                raise AssertionError('lifecycle')
            events.append('finished')
            self.take.finish()
            self.spent=m.complete=m.blocked=True
            return primary

    def emit(push):
        for k,p in zip(m.keys,pred):
            push(k,p,np.zeros((30,2),np.float64),True,mask30=np.ones(30,bool))
        if change=='swap':
            row=keep.cap.rows[0]
            row['mask30']=L.post.frozen(row['mask30'])
        events.append('last')

    def create(b,k,body):
        if b is not independent or k in writes:
            raise AssertionError('write binding')
        name=sha(serial(b)+b'\0'+k.encode('ascii'))
        writes[k]=exclusive(F/(name+'.toy'),body)
        events.append('put.'+k)
        return name

    def lookup(b,k):
        if k in reads:
            raise AssertionError('repeat read')
        result=observe(b,k)
        reads.append(k)
        events.append('get.'+k)
        return result

    def encode(k,obj):
        # This is a fabricated, bounded byte pattern containing a toy-object digest.
        # No Python object or row is saved. It is not a deployed codec.
        if k=='primary' and obj is not primary:
            raise AssertionError('different primary')
        return (b'WF-TEST-'+k.encode()+b'-'+sha256(pickle.dumps(obj,protocol=5)).digest()
                + b'X'*(1021+len(k)))

    def prediction(obj):
        if obj is not primary or reads!=['primary']:
            raise AssertionError('primary not read')
        events.append('checks')
        return 'toy'

    def retention(handle,packs,records,**kw):
        if packs is not m.packages or len(records)!=3*m.n:
            raise AssertionError('retention scope')
        legacy['retention']=dict(count=len(records))
        return legacy['retention']

    def means(handle,rows,**kw):
        legacy['means']={k:dict(count=len(v[3])) for k,v in rows.items()}
        return legacy['means']

    def prior_receipts(sc,k,ref,out):
        return sc is scope and out is legacy[k] and ref.digest==sha(encode('primary',primary))

    site=NS(enter=enter,p7=NS(P7=P7),host=NS(Host=Host),
        inputs=NS(comparison=None,actual=None,roster=scope.roster,exposure_bytes=b'toy',
                  exposure_sha=sha(b'toy'),exposure=None,same_pass=None,isolation=None,core=None,report=None),
        writer=NS(identity='toy-put',create=create), reader=NS(identity='toy-read',lookup=lookup),
        encode=encode,ret=NS(save=retention),means=NS(MENUS=('swap','native','calibrated'),save=means),
        check_saved=prior_receipts,open_new=None,open_means=None,predictions=NS(check=prediction),scale=None)
    reasons={'revision':'installed software','member':'member version','late':'late install',
             'generation':'lease expired','swap':'borrow changed'}
    if change=='ok':
        catalog=exclusive(F/'toy.catalog', serial(independent))
        tracemalloc.start()
        start=time.perf_counter_ns()
    try:
        prev,extra,receipts=A.consume(L,scope,m.packages,day,versions,observed,site,emit)
    except A.Mismatch as e:
        if change not in reasons:
            raise
        eq('expected rejection',str(e),reasons[change])
        eq('blocked before primary',(writes,reads,m.complete),({},[],False))
        eq('first producer allowed','first' in events,change in ('generation','swap'))
    else:
        eq('normal only',change,'ok')
        eq('independent returns',tuple(receipts),A.PURPOSES)
        eq('one write and read per purpose',(tuple(writes),tuple(reads)),(A.PURPOSES,A.PURPOSES))
        eq('primary token preserved',receipts['primary'] is prev[0][0][0],True)
        eq('original outputs reached both branches',
           ('shared3' in extra['forced'],'pairs' in extra['bilateral']),(True,True))
        eq('install to close',events,['entered','p7','first','last','finished','put.primary',
            'get.primary','checks','put.prior','get.prior','put.forced','get.forced',
            'put.bilateral','get.bilateral','released'])
        eq('all pushes in lease',live.count('push'),m.n)
        current,peak=tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print('parent traced current and peak B from before install',current,peak,
              'elapsed ns',time.perf_counter_ns()-start)
        print('toy logical B',writes,'catalog B',catalog,'sum B',sum(writes.values())+catalog,
              'if 4096 B allocation units, round-up only B',
              sum(((x+4095)//4096)*4096 for x in [*writes.values(),catalog]))
    eq('release exactly once',closed,['released'])
    if hasattr(keep,'cap'):
        eq('lists closed',(len(keep.cap.rows),len(keep.cap.metrics)),(0,0))
    return scope,independent


def missing_ack(scope,b):
    calls=[]
    class LostAcknowledgement(RuntimeError):
        pass
    def lose(auth,k,v):
        calls.append(exclusive(F/'unconfirmed.toy',v))
        raise LostAcknowledgement('synthetic after close')
    port=A.Outputs(L.parent,scope,b,NS(identity=b.writer_id,create=lose),
                   NS(identity=b.reader_id),lambda label:None)
    try:
        port.put_once(scope,'primary',b'pc-lost')
    except LostAcknowledgement as e:
        eq('injected missing acknowledgement',str(e),'synthetic after close')
    else:
        raise AssertionError('lost acknowledgement not propagated')
    try:
        port.put_once(scope,'primary',b'pc-change')
    except A.Mismatch as e:
        eq('second attempt stopped in memory',str(e),'spent or pending')
    else:
        raise AssertionError('attempt was not refused')
    eq('single on-disk body',(calls,(F/'unconfirmed.toy').read_bytes()),([7],b'pc-lost'))


def main():
    global A,L,versions,actual
    A,L,versions,actual=load()
    F.mkdir()
    sc,b=run_case('ok')
    for k in ('revision','member','late','generation','swap'):
        run_case(k)
    missing_ack(sc,b)
    pin(READER,RH)
    print('PASS service / 4 independent lookups / 5 binding controls / 1 lost reply / PC toys only')


if __name__=='__main__':
    with (D/'records/service.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
