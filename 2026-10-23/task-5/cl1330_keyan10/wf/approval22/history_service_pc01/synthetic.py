"""Isolated synthetic exercise. No network, site files, subprocess, crypto or random keys.
Three in-memory owners with separate fake record stores. Fake job buffers have no fileno.
The frozen relay loader verifies its normal PC source pins, never an SSH executable.
"""
import hashlib
import io
import json
import os
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS

ROOT = Path(__file__).resolve().parent
T = ROOT.parents[3]
W = T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel'
Q = T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split'


def source(name, path, pin):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != pin or path.resolve(strict=True) != path:
        raise ValueError('source binding')
    mod = ModuleType(name)
    mod.__file__ = str(path)
    exec(compile(raw, str(path), 'exec', dont_inherit=True), vars(mod))
    return mod


H = source('history', ROOT/'history.py', '40d1ef120f9eb091c1c5582bf24de0158a403f08a1ce62256fb66b164684836a')
J = source('join142_pc', W/'pc13/join142_pc.py', '24ae4cbdb2013cb857d643024af3c1229c25e4b01b1c5e1e21412cb2a496dd19')
E = source('ends13', W/'pc13/ends13.py', 'b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6')
S = source('split', Q/'split.py', '7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3')
R = source('relay30',W/'r2/relay30.py','93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e')
wire, sha = R.wire, R.sha
enc = lambda x: wire(x)+b'\n'
pin = lambda s: sha(('NOT-A-CREDENTIAL/'+str(s)).encode('ascii'))
check = H.need


# This is a Path for comparison with the frozen argv validators. Never open a real exe.
class MemoryOnly(type(Path())):
    def read_bytes(self):
        return b'inert fixture only'


EXE = MemoryOnly('NO_EXECUTABLE')
load_original = J._module
def isolated(k, raw):
    mod = load_original(k,raw)
    if k == 'relay30':
        mod.SSH = EXE
        mod.SSH_HASH = sha(b'inert fixture only')
    return mod
J._module = isolated


def synthetic_args(h):
    # Invalid command by design. Strings checked only, never passed to any launcher.
    flags = ['-T','BatchMode=yes','StrictHostKeyChecking=yes','ForwardAgent=no','ClearAllForwardings=yes']
    if h == 142:
        flags += ['PasswordAuthentication=no','UserKnownHostsFile='+str(T/'cl471_wayformer_training/remote/known_hosts_142')]
    suffix = ('10.4.42.241' if h == 241 else '10.2.15.142')
    return [str(EXE),*flags,'thsxw@'+suffix,'<NO COMMAND>']


class Buffer:
    """Paired streams. Bounded waits, fragmented reads, no OS handles."""
    def __init__(self,b):
        self.b, self.buf, self.end = b, bytearray(), False

    def write(self,x):
        with self.b.cv:
            check(not self.end and not self.b.stop)
            n = min(27,len(x))
            self.buf.extend(x[:n])
            self.b.cv.notify_all()
            return n

    def read(self,n):
        with self.b.cv:
            self.b.wait(lambda: self.buf or self.end)
            n = min(n,19,len(self.buf))
            v = bytes(self.buf[:n])
            del self.buf[:n]
            return v

    def shut(self):
        with self.b.cv:
            self.end = True
            self.b.cv.notify_all()


class Handle:
    def __init__(self,b,writer=False):
        self.b,self.writer,self.closed = b,writer,False
    def read(self,n):
        check(not self.closed and not self.writer)
        return self.b.read(n)
    def write(self,x):
        check(not self.closed and self.writer)
        return self.b.write(x)
    def flush(self):
        check(not self.closed)
    def close(self):
        self.closed=True
        if self.writer:
            self.b.shut()


class Job:
    text_mode=False
    returncode=None
    def __init__(self,b,h):
        self.b,self.h,self.args = b,h,synthetic_args(h)
        self.stderr=io.BytesIO(b'bad' if h==241 and b.fault=='stderr' else b'')
        x,y=Buffer(b),Buffer(b)
        self.stdin,self.stdout=Handle(x,True),Handle(y)
        self.ends=Handle(x),Handle(y,True)
    def poll(self):
        return self.returncode
    def wait(self,timeout):
        check(timeout>0 and self.stdin.closed)
        self.b.wait(lambda: self.h in self.b.exit)
        check(not self.stdin.b.buf)
        self.returncode=3 if self.b.fault=='ssh exit' and self.h==142 else self.b.exit[self.h]
        return self.returncode


class World:
    def __init__(self,fault=None):
        self.fault=fault
        self.cv=threading.Condition()
        self.stop=False
        self.offset=0
        self.claims=set()
        self.published={}
        self.term={}
        self.exit={}
        self.launched=[]
        self.handles=[]
        self.reads=[]
        self.stores={h:{} for h in (241,142,'pc')}
        self.jobs={h:Job(self,h) for h in H.HOSTS}
        self.members={'cache/INDEX.json':pin('index'), 'cache/'+pin('wid')+'.npz':pin('shard')}
        p = dict(cache_sha256=pin('index'), projection_sha256=pin('proj'), windows=1,actions=32,
                 common_sha256=pin('common'),comparison_sha256=pin('comparison'),preflight_sha256=pin('pre'))
        prev = {n:pin('done'+n) for n in H.NAMES}
        link=S.handoff_link(pin('item'),pin('inventory'),'project',prev['project'],p,self.members,[])
        spec=R.spec('project',pair=pin('pair'),item13_sha256=pin('item'),inventory_sha256=pin('inventory'),
                    link=link,limit_bytes=512,files=2,expires_ns=time.time_ns()+60*10**9)
        self.spec=spec
        pins={}
        for h in H.HOSTS:
            a=dict(phase=H.PHASE[h],scope='Wayformer-nuPlan-7b',truth_join=False,
                   signed_at='SIMULATED', owner='SIMULATED',attempt=1, inventory_sha256=pin('inventory'),
                   item13_sha256=pin('item'),prior=prev,accepted_comparison=pin('comparison'),
                   transfer_links={'project':link},transfer_limit_bytes={'project':512})
            if h==142 and fault=='compare done confusion': a['accepted_comparison']=prev['compare']
            if h==241 and fault=='sender link': a['transfer_links']['project']=pin('substitute')
            if h==142 and fault=='truth': a['truth_join']=True
            raw=enc(a) if h==142 else wire(a)
            self.stores[h]['permit']=raw
            pins[str(h)]=sha(raw)
        a=self.a=dict(issue='SYNTHETIC_NOT_USABLE',spec=spec,permit_pins=pins,prior=prev,project_pin=p,
                     manifest_sha256=S.canonical_hash(self.members),accepted_sha256=pin('old'),
                     argv_sha=[sha(wire(synthetic_args(h))) for h in H.HOSTS],
                     not_before_ns=time.time_ns()-10**9)
        self.raw=wire(a)
        self.oid=sha(self.raw)
        # Obvious, fixed, non-secret test markers. No Offer or channel object is built.
        self.pubs={h:dict(host=h,spec_sha256=sha(wire(spec)),keys=k*64+l*64)
                   for h,k,l in [(241,'1','2'),(142,'3','4')]}
        self.tag=R.pair_sha(spec,self.pubs[241],self.pubs[142])
        self.ack=dict(stage='project',link=link,manifest=a['manifest_sha256'],files=2,bytes=41)
        cells=[(142,R.READY,64),(241,R.LAST,220),(142,R.GOT,32),(241,R.DATA,57),
               (142,R.GOT,32),(241,R.END,64),(142,R.ACK,64),(241,R.SEAL,64),(142,R.FINAL,64)]
        self.packets=[]
        data=[b'',b'']
        counts=[0,0]
        for h,k,n in cells:
            i=H.HOSTS.index(h)
            frame=R.HEADER.pack(n,k,counts[i])+bytes([k])*n+b'?'*16
            self.packets.append((h,k,frame))
            data[i]+=frame
            counts[i]+=1
        self.cr = dict(session=self.tag,stage='project',link=link,files=2,bytes=41,ack_sha256=sha(enc(self.ack)),
                       frames=counts,wire_sha256=list(map(sha,data)),wire_bytes=list(map(len,data)))

    def time_ns(self): return time.time_ns()+self.offset
    def monotonic_ns(self): return time.monotonic_ns()
    def order(self): return H.Order(R,self.raw,self.oid)
    def wait(self,test):
        with self.cv:
            ok=self.cv.wait_for(lambda: self.stop or test(),timeout=3)
            if not ok: raise TimeoutError('test guard')
            check(not self.stop)
    def hold(self,oid,h):
        with self.cv:
            self.stop=True
            self.cv.notify_all()

    @contextmanager
    def claim_once(self,h,oid,issue,until):
        with self.cv:
            check(oid==self.oid and issue==self.a['issue'] and h not in self.claims)
            self.claims.add(h)
        yield Port(self,h)
        if self.fault=='context exit' and h=='pc': raise ValueError('outer exit')


class Port:
    def __init__(self,b,h):
        self.b,self.h,self.d,self.f=b,h,b.stores[h],b.fault
    def clear(self,oid,h,u):
        return (not self.b.stop and h==self.h and oid==self.b.oid and
                not (self.f=='stop after spend' and 'spent' in self.d))
    def put_exclusive(self,name,raw,u):
        check(name not in self.d)
        if self.f=='persist failed' and name=='receive_history.transport.json': return False
        self.d[name]=raw
        return True
    def read_bound(self,name,u):
        self.b.reads.append((self.h,name))
        x=self.d[name]
        if self.f=='readback '+name: return x+b'x'
        return x
    def local_path(self,name): return '/SYNTHETIC/'+name
    def publish_once(self,oid,h,raw,u):
        with self.b.cv:
            check(h==self.h and h not in self.b.published and raw==wire(self.b.pubs[h]))
            self.b.published[h]=raw
            self.b.cv.notify_all()
        return self.f!='publish failed'
    def authenticated_public(self,oid,h,u):
        self.b.wait(lambda:h in self.b.published)
        if self.f=='sibling public' and h==241: return self.b.published[142] if 142 in self.b.published else b'{}'
        if self.f=='duplicate keys' and h==142: return wire(dict(self.b.pubs[h],keys='1'*64+'4'*64))
        return self.b.published[h]
    def authenticated_go(self,oid,h,tag,u):
        check(len(self.b.published)==2 and tag==self.b.tag and oid==self.b.oid)
        if self.f=='expired wait': self.b.offset=61*10**9
        if self.f=='missing GO' and h==142: raise TimeoutError('missing vote')
        # Pre-scripted external verdict, not an approval issued by the service.
        vote=dict(host=h,order=self.b.oid,session=self.b.tag,permit=self.b.a['permit_pins'][str(h)],go=True)
        if self.f=='replayed vote': vote['session']=pin('stale')
        if self.f=='wrong permit': vote['permit']=pin('stale')
        if self.f=='single GO' and h==142: vote['go']=False
        return wire(vote)
    def take_pair_once(self,oid,tag,u):
        check('spent' in self.d and self.h not in self.b.handles)
        self.b.handles.append(self.h)
        rx,tx=self.b.jobs[self.h].ends
        return rx,rx if self.f=='same endpoint pipe' else tx
    def binary_jobs_once(self,oid,tag,u):
        check(self.h=='pc' and 'spent' in self.d and self.h not in self.b.handles)
        self.b.handles.append(self.h)
        a,b=self.b.jobs.values()
        if self.f=='argv': a.args[-1]='CHANGED'
        if self.f=='alias': b.stderr=a.stderr
        return (b,a) if self.f=='swapped jobs' else (a,b)
    def publish_terminal_once(self,oid,h,raw,u):
        with self.b.cv:
            check(h==self.h and self.b.exit[h]==0 and raw==self.d['terminal'] and h not in self.b.term)
            self.b.term[h]=raw
            self.b.cv.notify_all()
        return True
    def authenticated_terminal(self,oid,h,tag,u):
        self.b.wait(lambda:h in self.b.term)
        t=json.loads(self.b.term[h])
        if self.f=='missing terminal' and h==142: raise TimeoutError('lost terminal')
        if self.f=='foreign terminal': t['host']=999
        if self.f=='false exit': t['child_exit']=False
        if self.f=='extra field': t['private']={}
        if self.f=='different closure' and h==142:
            t['closure']['wire_sha256'][0]=pin('wrong')
            t['transport_sha256']=sha(enc(t['closure']))
        return wire(t)

    def start_child_once(self,oid,h,u):
        check(h==self.h and h not in self.b.launched)
        self.b.launched.append(h)
        self.u=u
        return 10000000+h
    def wait_child(self,pid,u):
        # Test port only. Emulate separate wait status without creating a child or an OS job.
        h,b=self.h,self.b
        try:
            H.child(b.order(),h,self,u,self.entry,b)
            check(h==142)
            rc=0
        except SystemExit as e:
            check(h==241)
            rc=e.code
        if self.f=='child exit': rc=1
        with b.cv:
            b.exit[h]=rc
            b.cv.notify_all()
        return (pid+1 if self.f=='different child' else pid),rc
    def entry(self,service,s,*rest):
        h,b=self.h,self.b
        if h==241:
            boot=NS(station=lambda svc,spec:NS(public=b.pubs[241],service=svc))
            def exchange(station):
                g=station.service.verified_transfer_for_this_process()
                if self.f=='normal return 241': return
                self.d['send_history.access.json']=enc(dict(phase=g.phase,permit=g.permit,inventory=g.inventory))
                self.stream(g.rx,g.tx,g.authenticated_rows,g.project_pin,g.prior_pins)
                self.d['send_history.ack.json']=enc(b.ack)
                self.d['send_history.transport.json']=enc(b.cr)
                g.tx.close()
                g.rx.close()
                self.d['send_history.done.json']=enc(dict(phase=g.phase,status='PASS',inventory=g.inventory,
                    permit=g.permit,item13=s['item13_sha256'],private=b.ack))
                if self.f=='foreign done': self.d['send_history.done.json']=enc({})
                raise SystemExit(0)
            E.enter241(boot,NS(exchange_from_verified_bootstrap=exchange),service,s)
        else:
            permit,prior=rest
            ctx=NS(permit=permit)
            def prepare(ctx,stage,**kw):
                check(stage=='project' and kw=={k:s[k] for k in ('pair','files','expires_ns')})
                return NS(host=142,spec=s,public=b.pubs[142])
            def complete(ctx,prior,local,**kw):
                check(set(prior)==set(H.NAMES) and prior['compare']['comparison']['sha256']==pin('comparison'))
                check(kw['approved_pair_sha']==b.tag and kw['permit_sha']==sha(self.d['permit']))
                check(kw['permit_pins']==b.a['permit_pins'] and kw['inventory_sha']==pin('inventory'))
                self.stream(kw['rx'],kw['tx'],kw['authenticated_rows'],kw['project_pin'],kw['prior_pins'])
                check(kw['persist'](b.cr) is True)
                kw['tx'].close()
                kw['rx'].close()
                return b.ack
            ep=NS(channel30=NS(r=R,rx=NS(encode=enc)),prepare=prepare,complete=complete)
            return E.enter142(ep,service,ctx,prior,s)

    def stream(self,rx,tx,rows,p,prior):
        b,h=self.b,self.h
        check(prior is None and p==b.a['project_pin'])
        S.stage_link('project',241,pin('inventory'),rows,{k:b.a['prior'][k] for k in H.NAMES[:2]})
        check(H.PHASE[h]+'.access.json' in self.d)
        pipe=R.Pipe(rx,tx,b.spec['expires_ns'])
        for origin,k,frame in b.packets:
            if origin==h:
                if h==142 and k==R.ACK:
                    # Stand in for the already tested private receiver/reconstruction.
                    self.d['project.intent']=enc(dict(stage='project',link=b.spec['link']))
                    self.d['project.ack']=enc(b.ack) if self.f!='damaged ack' else enc({})
                    proj=dict(cache_sha256=pin('index'),windows=1,actions=32,
                        comparison=dict(sha256=pin('comparison')),
                        common=dict(path=self.local_path('common_windows.json'),sha256=pin('common')),
                        preflight=dict(path=self.local_path('inputs.json'),sha256=pin('pre')))
                    if self.f=='remote ref': proj['common']['path']='remote'
                    self.d['project142.json']=enc(proj)
                if self.f=='cut data' and k==R.DATA:
                    pipe.put(frame[:18])
                    tx.close()
                    raise EOFError('cut')
                if self.f=='damaged serial' and k==R.LAST: frame=frame[:12]+b'\1'+frame[13:]
                pipe.put(frame)
                if self.f=='trailer' and k==R.FINAL: pipe.put(b'!')
            else:
                check(pipe.get(len(frame))==frame)


def run(fault=None):
    b=World(fault)
    results,errors={},{}
    registrar=H.Registrar(b.order(),b,b)
    def work(h):
        try:
            if h=='pc': results[h]=J.relay_one(registrar,b.spec)
            else: results[h]=H.supervise(b.order(),h,b,b)
        except BaseException as e:
            errors[h]=e
            b.hold(b.oid,h)
    workers=[threading.Thread(target=work,args=(h,)) for h in (241,142,'pc')]
    for t in workers:t.start()
    for t in workers:t.join(5)
    assert all(not t.is_alive() for t in workers)
    assert all(isinstance(ex,(ValueError,TimeoutError,EOFError)) or (fault=='normal return 241' and str(ex)=='241 exit unknown') for ex in errors.values()),errors
    assert not any(str(ex)=='test guard' for ex in errors.values()),errors
    if fault is None:
        assert not errors,errors
        assert results['pc']==b.tag and not b.stop
        assert b.claims==set(b.handles)=={241,142,'pc'}
        assert set(b.stores['pc'])=={'spent','reconciled'}
        doc=json.loads(b.stores['pc']['reconciled'])
        assert set(doc)=={'order','stage','link','relay','terminals'}
        assert doc['terminals']=={str(k):sha(v) for k,v in b.term.items()}
        assert doc['relay']['exit_codes']==[0,0] and doc['relay']['eof'] is True
        assert all((h,'spent') in b.reads for h in b.claims)
        assert all(results[h]==sha(b.term[h]) and json.loads(b.term[h])['closure']==b.cr for h in H.HOSTS)
        assert all(h=='pc' and name in ('spent','reconciled') for h,name in b.reads if h=='pc')
        before=dict(b.stores['pc'])
        for reg in (registrar,H.Registrar(b.order(),b,b)):
            try:
                with reg.consume_once('project'): raise AssertionError('replay')
            except ValueError: pass
        assert b.stores['pc']==before
    else:
        assert b.stop and 'pc' in errors and 'pc' not in results,(fault,errors)
        if fault not in ('context exit','readback reconciled'):
            assert 'reconciled' not in b.stores['pc'],fault
        if fault in BLOCK:
            assert not b.handles,(fault,b.handles)
        if fault in ('child exit','different child','normal return 241'):
            assert not b.term or 241 not in b.term
        if fault in ('damaged ack','persist failed','remote ref'):
            assert 'receive_history.done.json' not in b.stores[142]
        if fault in ('argv','cut data','alias','stderr','ssh exit'):
            assert 'spent' in b.stores['pc']
    print('ok',fault or 'complete, dual closure, two replay refusals')


BLOCK = ['truth','compare done confusion','sender link','publish failed','sibling public',
         'duplicate keys','expired wait','missing GO','replayed vote','wrong permit','single GO',
         'stop after spend','readback spent']
LATER = ['same endpoint pipe','swapped jobs','alias','argv','cut data','damaged serial','trailer',
         'damaged ack','remote ref','persist failed','readback receive_history.transport.json',
         'normal return 241','foreign done','child exit','different child','ssh exit','stderr',
         'missing terminal','foreign terminal','false exit','extra field','different closure',
         'readback terminal','readback reconciled','context exit']


if __name__=='__main__':
    assert __debug__
    b=World()
    bad=[dict(b.a,manifest_sha256=pin('index')),dict(b.a,prior=dict(b.a['prior'],project=pin('wrong'))),
         dict(b.a,spec=dict(b.spec,files=True)),dict(b.a,project_pin=dict(b.a['project_pin'],windows=2)),
         dict(b.a,extra=True)]
    for a in bad:
        try: H.Order(R,wire(a),sha(wire(a)))
        except ValueError: pass
        else: raise AssertionError('order')
    run()
    for failure in BLOCK+LATER: run(failure)
    print('SIMULATED only. success=1 replay=2 malformed_order=%d before_handles=%d interrupted=%d'%(
          len(bad),len(BLOCK),len(LATER)))
