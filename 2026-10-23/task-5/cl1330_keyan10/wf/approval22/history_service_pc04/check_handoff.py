"""PC04 delta only. Stop at the handle boundary. Zero frames, network or OS jobs.
The old fixture supplies inert objects, no old test entry point is called.
"""
import hashlib
import json
import threading
from contextlib import contextmanager
from pathlib import Path
from types import ModuleType

assert __debug__
D = Path(__file__).resolve().parent


def load(name, path, pin):
    raw = path.read_bytes()
    assert path.resolve(strict=True) == path and hashlib.sha256(raw).hexdigest() == pin
    m = ModuleType(name)
    m.__file__ = str(path)
    exec(compile(raw, str(path), 'exec', dont_inherit=True), vars(m))
    return m


F = load('fixture', D.parent/'history_service_pc01/synthetic.py',
         'a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa')
H = load('pc03', D.parent/'history_service_pc03/history.py',
         '50eb8c00ad3675ae3224beaaffa4aa5b9ce1fb4507fb05f95073aed6b5d668b4')
P = load('adapter', D/'handoff.py',
         '774d5746e3c022130358ccca53056f6d3d86cde941e6a2f2cc48fef1296b6af2')
R, pin, wire, sha = F.R, F.pin, F.wire, F.sha


class CutHere(Exception):
    """The test deliberately stops before relay. No synthetic success receipt."""


class World(F.World):
    def __init__(self, case):
        super().__init__()
        self.case = case
        self.ready, self.links, self.wrap, self.sealed = {}, {}, {}, None
        self.reviews, self.issued, self.bound, self.steps = [], [], [], []
        self.args = [F.synthetic_args(h) for h in H.HOSTS]
        for h in H.HOSTS:
            d = self.stores[h]
            payload = dict(json.loads(d['permit']), required_free_bytes=900,
                           required_inodes=90, capacity_sha256=pin(h))
            d['permit'] = wire(payload)
            self.a['permit_pins'][str(h)] = sha(d['permit'])
        self.raw = wire(self.a)
        self.oid = sha(self.raw)
        self.runs = dict(order=self.oid,session=self.tag,pc=pin('pc'))
        for i,h in enumerate(H.HOSTS):
            self.runs[str(h)] = dict(job=pin(('job',h)), supervisor=pin(('parent',h)),
                                     bridge=pin(('bridge',h)), argv_sha256=self.a['argv_sha'][i])
        self.errors = []

    def order(self):
        return H.Order(R,self.raw,self.oid)

    @contextmanager
    def claim_once(self,h,oid,issue,u):
        assert h == 'pc' and not self.claims and oid == self.oid
        self.claims.add(h)
        p = Port(self,h)
        if self.case == 'missing capability':
            p.release_if_clear_once = None
        yield p


class Port(F.Port):
    def authenticated_plan(self,oid,h,step,u):
        b = self.b
        assert (oid,h) == (b.oid,self.h)
        b.steps.append((h,step))
        if step == 'launch':
            assert set(b.ready) == set(H.HOSTS) and not b.issued and 'spent' in self.d
        row = dict(order=oid,role=h,step=step,spec=dict(b.spec),
                   permit_pins=dict(b.a['permit_pins']),argv=[list(a) for a in b.args])
        if b.case == step + ' args':
            row['argv'][1][-1] += ' changed'
        if b.case == step + ' peer':
            row['permit_pins']['142'] = pin('stale')
        if b.case == step + ' spec':
            row['spec']['expires_ns'] -= 1
        return wire(row)

    def request_local_review_once(self,oid,h,tag,u):
        b = self.b
        assert (oid,h,tag) == (b.oid,self.h,b.tag) and (h,'go') in b.steps
        assert h not in b.reviews
        b.reviews.append(h)
        return True

    def mark_ready_once(self,oid,h,tag,raw,u):
        b = self.b
        assert h in b.reviews and 'spent' in self.d and not b.issued
        assert raw == wire(dict(host=h,order=oid,session=tag,spent=sha(self.d['spent'])))
        with b.cv:
            assert h not in b.ready
            b.ready[h] = raw
            b.cv.notify_all()
        return True

    def authenticated_ready(self,oid,h,tag,u):
        self.b.wait(lambda:h in self.b.ready)
        return self.b.ready[h]

    def current_run(self,oid,u):
        return self.b.runs['pc']

    def submit_once(self,oid,h,tag,argv,u):
        b = self.b
        assert h == H.HOSTS[len(b.issued)] and argv == tuple(F.synthetic_args(h))
        assert not b.links and not b.handles and b.steps[-1] == ('pc','launch')
        with b.cv:
            b.issued.append(h)
            if len(b.issued) == 2:
                for k in H.HOSTS:
                    run = dict(b.runs[str(k)])
                    if k == 142 and b.case == 'crossed bridge':
                        run['bridge'] = b.runs['241']['bridge']
                    b.links[k] = wire(dict(order=oid,host=k,session=tag,run=run,
                                           ready_sha256=sha(b.ready[k])))
                b.cv.notify_all()
        return b.jobs[h]

    def authenticated_connection(self,oid,h,tag,u):
        b = self.b
        if self.h == 'pc':
            assert b.issued == list(H.HOSTS)
        b.wait(lambda:h in b.links)
        return b.links[h]

    def authenticated_runs(self,oid,tag,u):
        b = self.b
        assert len(b.links) == 2 and not b.handles
        return wire(b.runs)

    def binary_jobs_once(self,oid,tag,u):
        b = self.b
        if b.case == 'same argv distinct object':
            return b.jobs[241],F.Job(b,142)
        return tuple(b.jobs.values())

    def bound_job(self,oid,h,j,u):
        b = self.b
        if b.case != 'same argv distinct object':
            assert j is b.jobs[h]
        assert b.sealed is None and not b.handles
        b.bound.append(h)
        return b.runs[str(h)]['job']

    def release_if_clear_once(self,oid,tag,record,u):
        b = self.b
        with b.cv:
            assert b.bound == list(H.HOSTS) and not b.handles and b.sealed is None
            if b.case == 'revoke in lock':
                b.stop = True
                b.cv.notify_all()
                return None
            assert not b.stop
            assert record == wire(dict(order=oid,session=tag,runs_sha256=sha(wire(b.runs)),
                        connected_sha256={str(k):sha(b.links[k]) for k in H.HOSTS}))
            b.sealed = record
            b.cv.notify_all()
            return record

    def wait_release(self,oid,h,tag,u):
        b = self.b
        with b.cv:
            assert b.wrap[h].state == 'connected'
            b.cv.notify_all()
        b.wait(lambda:b.sealed is not None)
        if b.case == 'corrupt release':
            return wire(dict(json.loads(b.sealed),order=pin('other')))
        return b.sealed

    def authenticated_runs_hash(self,oid,tag,u):
        return pin('earlier') if self.b.case == 'stale roster on host' else sha(wire(self.b.runs))

    def take_pair_once(self,oid,tag,u):
        b = self.b
        with b.cv:
            assert b.sealed and b.wrap[self.h].state == 'released' and not b.stop
            value = super().take_pair_once(oid,tag,u)
            b.cv.notify_all()
            return value

def setup(b):
    for h in H.HOSTS:
        p = b.wrap[h] = P.StationPort(H,b.order(),h,Port(b,h),b.spec)
        assert p.publish_once(b.oid,h,wire(b.pubs[h]),None)
    for h,p in b.wrap.items():
        for k in H.HOSTS:
            p.authenticated_public(b.oid,k,None)
        for k in H.HOSTS:
            p.authenticated_go(b.oid,k,b.tag,None)
        # Enter directly at the already reserved post-capacity boundary.
        d = b.stores[h]
        d['spent'] = wire(dict(order=b.oid,role=h,session=b.tag,votes=H.vote_pins(b.order(),b.tag)))
        if h == 142:
            d['receive_history.access.json'] = F.enc(H.access(b.order(),h))


def check_early(case):
    b = World(case)
    try:
        setup(b)
    except ValueError:
        assert not b.reviews and not b.issued and not b.handles
        assert len(b.published) == (0 if case.startswith('publish') else 2)
        print(case, 'refused before publication or review')
    else:
        raise AssertionError(case)


def probe(case):
    b = World(case)
    setup(b)
    def station(h):
        try:
            b.wrap[h].take_pair_once(b.oid,b.tag,None)
        except BaseException as e:
            b.errors.append(e)
            b.hold(b.oid,h)
    threads = [threading.Thread(target=station,args=(h,)) for h in H.HOSTS]
    for t in threads:
        t.start()
    try:
        b.wait(lambda:len(b.ready)==2)
        with P.Registrar(H,b.order(),b,b.spec).consume_once('project') as live:
            b.wait(lambda:all(p.state == 'connected' for p in b.wrap.values()))
            assert not b.handles and not b.sealed and not b.bound
            if case == 'roster drift between attach and checks':
                b.runs['142']['supervisor'] = pin('changed')
            live.approved_binary_handles()
            b.wait(lambda:len(b.handles) == 2)
            assert case == 'boundary' and all(p.state in ('released','taken') for p in b.wrap.values())
            raise CutHere
    except CutHere:
        assert case == 'boundary'
    except ValueError:
        assert case != 'boundary'
    finally:
        for t in threads:
            t.join(4)
        assert all(not t.is_alive() for t in threads)
    assert b.stop and 'reconciled.pending' not in b.stores['pc']
    assert all(isinstance(e,ValueError) for e in b.errors)
    assert all('spent' in b.stores[h] for h in H.HOSTS)
    assert 'receive_history.access.json' in b.stores[142]
    assert not any(j.stdin.b.buf or j.stdout.b.buf for j in b.jobs.values())
    if case == 'boundary':
        assert len(b.handles) == 2 and not b.errors
    else:
        assert not b.handles
    early = case.startswith('launch') or case == 'missing capability'
    assert len(b.issued) == (0 if early else 2)
    assert (b.sealed is not None) == (case in ('boundary','corrupt release','stale roster on host'))
    print(case, 'submitted',len(b.issued),'bound',len(b.bound),'handed',len(b.handles))


if __name__ == '__main__':
    for phase in ('publish','go'):
        for field in ('args','peer','spec'):
            check_early(phase+' '+field)
    for case in ('boundary','missing capability','launch args','launch peer','launch spec',
                 'crossed bridge','roster drift between attach and checks','same argv distinct object',
                 'revoke in lock','corrupt release','stale roster on host'):
        probe(case)
    print('Adapter boundaries only. All probes stopped. No relay, terminal or adoption.')
