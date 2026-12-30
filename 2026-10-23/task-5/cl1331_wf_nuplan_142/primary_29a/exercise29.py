"""File-level PC fixture. No trial entry points or non-toy payloads."""
import contextlib
from dataclasses import asdict, replace
import gc
from hashlib import sha256
import json
import os
from pathlib import Path
import pickle
import subprocess
import sys
import time
import traceback
import tracemalloc
from types import ModuleType, SimpleNamespace as NS
from weakref import ref
import numpy as np

D = Path(__file__).resolve().parent
F = D/'records/files'
READER = D/'reader29.py'
SLOTS = ('primary', 'prior', 'forced', 'bilateral')
PROBES = ('handoff','put.primary','confirmed.primary','borrowed','return','confirmed.bilateral')


def sha(raw):
    return sha256(raw).hexdigest()


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(',',':'), allow_nan=False).encode('ascii')


def eq(title, seen, expected):
    print(title, 'observed', seen, 'expected', expected, flush=True)
    if seen != expected:
        raise AssertionError(title)


def load(name, path, expected):
    raw = path.read_bytes()
    eq(path.name, sha(raw), expected)
    x = sys.modules[name] = ModuleType(name)
    x.__file__ = str(path)
    exec(compile(raw,str(path),'exec'), x.__dict__)
    return x


def child(case, slot):
    p = subprocess.run([sys.executable, '-IBS','-X','utf8',str(READER),case,slot],
                       close_fds=True, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, check=False, timeout=30)
    eq('child exit '+case+'/'+slot, (p.returncode,p.stderr), (0,b''))
    meta,raw = p.stdout.split(b'\n',1)
    info = json.loads(meta)
    eq('distinct process', info['pid'] != os.getpid(), True)
    print('caller pid', os.getpid(), 'child pid', info['pid'])
    return info,raw


def exclusive(path, data):
    with path.open('xb') as f:
        eq('fixture bytes '+path.name, f.write(data), len(data))


def statset(root):
    return {p.name:(p.stat().st_size, p.stat().st_mtime_ns, p.stat().st_ino)
            for p in root.iterdir()}


class Lost(Exception):
    pass


def run(case, svc, lib, versions, actual, maker, fs, link):
    print('BEGIN',case)
    m,scope,day,primary,source = maker.inputs()
    route = F/case
    route.mkdir()
    exp = svc.Binding('Wayformer/nuPlan/7b','pc-new-set',91,scope.package_sha,
                      scope.key_sha,sha(day),
                      tuple((s,sha(canon(['toy-ledger',s]))) for s in (20261006,20261007,20261008)),
                      svc.version_pairs(versions),tuple((k,'pc-only-'+k) for k in svc.EXTERNAL),
                      'toy-issuer','toy-observer')
    catalog = canon(asdict(exp))
    exclusive(route/'reader.catalog',catalog)
    obs = replace(exp,software=actual,
                  systems=tuple((p['system'],p['ledger_sha']) for p in m.packages.values()))
    cap, stamps, decoded, encoded, first, legacy = NS(), [], [], {}, [], {}
    events, probes = [], []

    def valid(b,stage):
        stamps.append(stage)
        if stage in PROBES:
            probes.append(stage)
            eq('live row '+stage, sum(w() is not None for w in first),14)
        return b is exp and 'released' not in events

    def close():
        eq('capture lists released before lease', (len(cap.store.rows),len(cap.store.metrics)),(0,0))
        events.append('released')

    def enter(sc):
        eq('fresh entry', sc is scope and not events, True)
        events.append('entered')
        return NS(binding=exp,valid=valid,release=close)

    class Prior:
        def __init__(self,packs,adapter):
            self.n = 0
            events.append('installed')
        def __call__(self,*row):
            self.n += 1
        def finish(self):
            eq('prior coverage',self.n,3*m.n)

    class Host:
        def __init__(self,blob,pin,packs,*,p7_module,roster,**kw):
            eq('producer inputs',(blob is day,pin==sha(day),packs is m.packages,roster is scope.roster),
               (True,)*4)
            self.main,self.s3,self.spent = m,NS(),False
            cap.store = p7_module
            self.take = p7_module.P7(packs,None)
        def push(self,key,by_seed,y,ok,*,mask30,reason):
            if m.next == 0:
                events.append('first')
            for s,(t,_,top) in by_seed.items():
                x = t[np.arange(len(top)),top].astype(np.float64)
                loss = 1000.*np.linalg.norm(x-y,axis=2).mean(axis=1)
                owner = np.repeat(loss[:,None],3,axis=1)
                if s==20261006 and not m.next:
                    cap.owner = owner
                q = owner.view()
                q.flags.writeable = False
                self.take(s,m.next,key,q,reason)
            m.next += 1
        def finish(self):
            eq('producer once', (self.spent,m.next), (False,m.n))
            self.take.finish()
            events.append('finished')
            self.spent = m.complete = m.blocked = True
            return primary

    def emit(push):
        y,mask = np.zeros((30,2),np.float64),np.ones(30,bool)
        for i,(key,block) in enumerate(zip(m.keys,source)):
            y.fill(0.)
            mask.fill(True)
            push(key,block,y,True,mask30=mask)
            if not i:
                first.extend(ref(a) for a in lib.parent.arrays(cap.store.rows,cap.store.metrics,svc.SYSTEMS))
                if case=='alias':
                    cap.owner[0,0] += 1.
            y.fill(-999.)
            mask.fill(False)
            for tup in block.values():
                for v in tup:
                    v.fill(0)
        events.append('last')
        eq('producer reused its buffers', (float(y[0,0]),bool(mask[0])),(-999.,False))
        eq('retained copies', (float(first[0]()[0,0]),bool(first[1]()[0])),(0.,True))

    def encode(kind,obj):
        eq('single encoder '+kind, (kind not in encoded,kind!='primary' or obj is primary),(True,True))
        # Toy bodies are deliberately complete. No deserializer exists here.
        encoded[kind] = pickle.dumps(obj,protocol=5)
        events.append('encode.'+kind)
        return encoded[kind]

    def lookup(b,slot):
        info,body = child(case,slot)
        data = info['binding']
        for k in ('systems','external','software'):
            data[k] = tuple(map(tuple,data[k]))
        read = svc.Binding(**data)
        refid = sha(canon([sha(catalog),slot,sha(encoded[slot]),len(encoded[slot])]))
        eq('independent identity and marker '+slot,
           (read==b==exp, info['kind'],info['ref']==refid,info['digest']==sha(body),
            info['length']==len(body), body==encoded[slot]), (True,slot,True,True,True,True))
        decoded.append(slot)
        events.append('get.'+slot)
        if case=='lost':
            raise Lost('fixture dropped reply')
        return read,slot,info['ref'],info['digest'],body

    def predictions(obj):
        eq('post-confirmation', (obj is primary,decoded,stamps.count('confirmed.primary')),
           (True,['primary'],1))
        events.append('checks')
        return 'toy'

    def retention(handle,packs,rows,**kw):
        eq('retention', (packs is m.packages,len(rows)),(True,3*m.n))
        legacy['retention'] = dict(count=len(rows))
        return legacy['retention']

    def means(handle,rows,**kw):
        legacy['means'] = {k:dict(count=len(v[3])) for k,v in rows.items()}
        return legacy['means']

    def check_saved(sc,k,r,v):
        return sc is scope and r.digest==sha(encoded['primary']) and v is legacy[k]

    site = NS(enter=enter,host=NS(Host=Host),p7=NS(P7=Prior),
              inputs=NS(comparison=None,actual=None,roster=scope.roster,exposure_bytes=b'toy',
                        exposure_sha=sha(b'toy'),exposure=None,same_pass=None,isolation=None,core=None,report=None),
              encode=encode,ret=NS(save=retention),means=NS(MENUS=('swap','native','calibrated'),save=means),
              check_saved=check_saved,open_new=None,open_means=None,predictions=NS(check=predictions),scale=None)
    if case=='ok':
        start = time.perf_counter_ns()
        tracemalloc.start()
    try:
        prior,extra,receipts = link.run(svc,lib,scope,m.packages,day,versions,obs,site,emit,
                                   authority=exp,directory=route,writer_id='toy-issuer',
                                   reader=NS(identity='toy-observer',lookup=lookup))
    except (fs.Stop,Lost) as exc:
        eq('intended stop '+case,str(exc),{'lost':'fixture dropped reply','alias':'first content'}[case])
        eq('no downstream',(legacy,'checks' in events,'confirmed.primary' in stamps),({},False,False))
    else:
        eq('only normal completes',case,'ok')
        print('capturing parent only traced current/peak B',tracemalloc.get_traced_memory(),
              'elapsed ns',time.perf_counter_ns()-start)
        tracemalloc.stop()
        eq('receipt and two joins', (tuple(receipts),prior[0][0][0] is receipts['primary'],
           'shared3' in extra['forced'],'pairs' in extra['bilateral']), (SLOTS,True,True,True))
        eq('ordered first probes',tuple(probes),PROBES)
        eq('confirmed results',tuple(x[10:] for x in stamps if x.startswith('confirmed.')),SLOTS)
        eq('retained services',sorted(legacy),['means','retention'])
        gc.collect()
        eq('weak handles after success',sum(w() is not None for w in first),0)
    kinds = {'ok':SLOTS, 'lost':('primary',),'alias':()}[case]
    expected_events = ['entered','installed','first','last']
    if kinds:
        expected_events += ['finished']
    for k in kinds:
        expected_events += ['encode.'+k,'get.'+k]
        if case=='ok' and k=='primary':
            expected_events.append('checks')
    eq('one generation and one release', events,expected_events+['released'])
    eq('one lookup per commit',(tuple(encoded),tuple(decoded)),(kinds,kinds))
    before = statset(route)
    names = ['attempt','reader.catalog']+[k+s for k in kinds for s in ('.body','.commit')]
    eq('permanent names',sorted(before),sorted(names))
    if kinds:
        info,empty = child(case,'restart')
        eq('fresh writer refused', (info['reason'],empty), ('occupied',b''))
        eq('unchanged sizes mtimes file identities',statset(route)==before,True)
    print('complete synthetic body lengths B', {k:len(x) for k,x in encoded.items()},
          'logical total including catalog B',sum(t[0] for t in before.values()))
    return exp


def faults(binding):
    # Independent, pre-constructed fixtures. No earlier artifact is changed.
    identity = sha(canon(asdict(binding)))
    value = b'pc-object'
    for case,why in (('partial','incomplete'), ('foreign','wrong attempt'), ('flip','commit binding')):
        here = F/case
        here.mkdir()
        copy = replace(binding,generation=binding.generation+1) if case=='foreign' else binding
        exclusive(here/'reader.catalog',canon(asdict(copy)))
        exclusive(here/'attempt',identity.encode())
        exclusive(here/'primary.body', b'pc-objecu' if case=='flip' else value)
        if case!='partial':
            exclusive(here/'primary.commit',canon([identity,'primary',sha(value),len(value)]))
        info,empty = child(case,'primary')
        eq('expected reader stop '+case,(info['reason'],empty),(why,b''))


def main():
    eq('fixed independent interpreter',sha(READER.read_bytes()),
       '39dc00b46e41c3830265c53e66bc8772dee5cfd513790c08c1c7db5ad094876a')
    fs = load('file29', D/'file29.py','a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205')
    link = load('connect29', D/'connect29.py','60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623')
    maker = load('p09_toy',D.parent/'evidence_link_pc_1228/prove_service.py',
                 '422e5c2ca168cebd6a65f0984dad3300e37c05389dafe79126d17d90476d0246')
    svc,lib,versions,actual = maker.load()
    maker.L = lib
    F.mkdir()
    for case in ('ok','lost','alias'):
        authority = run(case,svc,lib,versions,actual,maker,fs,link)
    faults(authority)
    print('RESULT: PASS')


if __name__=='__main__':
    with (D/'records/exercise29.txt').open('x', encoding='utf8') as f, \
          contextlib.redirect_stdout(f), contextlib.redirect_stderr(f):
        try:
            main()
        except BaseException:
            traceback.print_exc()
            raise
